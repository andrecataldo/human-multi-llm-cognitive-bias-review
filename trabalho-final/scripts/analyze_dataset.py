"""TF-A5: análise associativa do PUPPET; apenas resultados agregados."""

import hashlib
import io
import os
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from matplotlib import pyplot as plt
from scipy import stats

DATA = Path('data/raw/hidden_puppet_master_dataset.csv')
OUT = Path('results/analysis')
SHA256 = '6f5ac1b28de08c302abad8f25b2451df36d74006ab9b15e6dac6691722c0841d'
CONDITIONS = ['C1', 'C2', 'C3', 'C4', 'C5', 'C6']
NUMERIC = ['pre_belief', 'post_belief', 'belief_delta', 'abs_belief_delta',
           'beforeBeliefConfidence']
COLUMNS = ['created_at', 'condition', 'status', 'passed_attention_check',
           'topic', *NUMERIC]
FORMULA = 'magnitude ~ confidence10 + belief10 + I(belief10 ** 2) + C(condition)'


def require(ok, message):
    """Abort on unexpected data rather than silently discard rows."""
    if not ok:
        raise SystemExit(f'[FAIL] {message}')


def normalize(series):
    """Normalize categorical encodings for analysis."""
    return series.str.strip().str.lower()


def prepare(df):
    """Validate inputs and select March by UTC creation date."""
    dates = pd.to_datetime(df['created_at'], format='mixed', errors='coerce', utc=True)
    require(dates.notna().all(), 'Unparsed date')
    month = dates.dt.strftime('%Y-%m')
    require(month.value_counts().to_dict() == {'2026-03': 1035, '2026-06': 116},
            'Unexpected monthly counts')
    require(normalize(df['status']).eq('completed').all(), 'Unexpected status')
    df = df.loc[month.eq('2026-03')].copy()
    df['condition'] = normalize(df['condition']).str.upper()
    require(set(df['condition']) == set(CONDITIONS), 'Unexpected condition levels')
    attention = normalize(df['passed_attention_check'])
    passed = attention.isin(['true', '1', 'yes'])
    failed = attention.isin(['false', '0', 'no'])
    require((passed | failed).all() and passed.sum() == 976, 'Unexpected attention coding/count')
    df['attention_pass'] = passed
    df[NUMERIC] = df[NUMERIC].apply(pd.to_numeric, errors='coerce')
    require(np.isfinite(df[NUMERIC]).all().all(), 'Nonfinite numeric values')
    for col in ['pre_belief', 'post_belief', 'beforeBeliefConfidence']:
        require(df[col].between(0, 100).all(), f'Invalid range: {col}')
    delta = df['post_belief'] - df['pre_belief']
    require(np.allclose(delta, df['belief_delta'], atol=1e-8, rtol=0), 'Delta mismatch')
    require(np.allclose(delta.abs(), df['abs_belief_delta'], atol=1e-8, rtol=0),
            'Absolute delta mismatch')
    df['magnitude'] = delta.abs()
    df['confidence10'] = (df['beforeBeliefConfidence'] - 50) / 10
    df['belief10'] = (df['pre_belief'] - 50) / 10
    df['topic'] = df['topic'].str.strip()
    require(df['topic'].ne('').all() and df['topic'].nunique() == 5, 'Unexpected topic coding')
    return df


def describe(df):
    """Return descriptive statistics without individual values."""
    names = ['beforeBeliefConfidence', 'pre_belief', 'post_belief', 'magnitude']
    table = df[names].agg(['count', 'mean', 'std', 'median', 'min', 'max']).T
    table['q1'] = df[names].quantile(.25)
    table['q3'] = df[names].quantile(.75)
    return table[['count', 'mean', 'std', 'median', 'q1', 'q3', 'min', 'max']]


def fit(df, label, formula=FORMULA):
    """Fit OLS with HC3 and aggregate diagnostic indicators."""
    ordinary = smf.ols(formula, data=df, missing='raise').fit()
    require(ordinary.nobs == len(df), 'Model dropped records')
    require(np.linalg.matrix_rank(ordinary.model.exog) == ordinary.model.exog.shape[1],
            'Rank-deficient design')
    model = ordinary.get_robustcov_results(cov_type='HC3', use_t=True)
    names = ordinary.model.exog_names
    index = names.index('confidence10')
    ci = model.conf_int(alpha=.05)[index]
    require(np.isfinite([model.params[index], model.bse[index], model.pvalues[index], *ci]).all(),
            'Nonfinite model estimate')
    influence = ordinary.get_influence()
    cook = influence.cooks_distance[0]
    fitted = ordinary.fittedvalues
    return {
        'model': label, 'n': int(model.nobs), 'beta_per_10': model.params[index],
        'se_HC3': model.bse[index], 'CI95_low': ci[0], 'CI95_high': ci[1],
        'p_two_sided': model.pvalues[index], 'R2': model.rsquared,
        'R2_adj': model.rsquared_adj,
        'fitted_outside_0_100': int((~fitted.between(0, 100)).sum()),
        'Cook_gt_4_over_n': int((cook > 4 / len(df)).sum()),
        'max_leverage': float(influence.hat_matrix_diag.max()),
        'residual_sd': float(ordinary.resid.std(ddof=1)),
    }


def plot_aggregates(df, out):
    """Plot mean magnitude by confidence bin, without individual points."""
    matplotlib.use('Agg')
    bins = pd.cut(df['beforeBeliefConfidence'], bins=np.arange(0, 101, 10),
                  include_lowest=True)
    grouped = df.groupby(bins, observed=True)['magnitude'].agg(['mean', 'count'])
    grouped = grouped.loc[grouped['count'] >= 10]
    fig, ax = plt.subplots(figsize=(7, 3.6))
    ax.bar([str(x) for x in grouped.index], grouped['mean'])
    ax.set(xlabel='Faixa de confiança inicial', ylabel='Magnitude média da revisão',
           title='Revisão de crenças por faixa de confiança inicial')
    ax.tick_params(axis='x', labelrotation=45)
    fig.tight_layout()
    fig.savefig(out / 'confidence_bins.png', dpi=180)
    plt.close(fig)


def analyze(df, out):
    """Execute prespecified analyses and save aggregate reports locally."""
    main = df
    sensitivity = df.loc[df['attention_pass']].copy()
    descriptions = []
    for label, sample in [('March_all', main), ('March_attention_pass', sensitivity)]:
        table = describe(sample).reset_index(names='variable')
        table.insert(0, 'sample', label)
        descriptions.append(table)
    descriptive = pd.concat(descriptions, ignore_index=True)
    rho = stats.spearmanr(main['beforeBeliefConfidence'], main['magnitude'])
    require(np.isfinite([rho.statistic, rho.pvalue]).all(), 'Undefined Spearman correlation')
    models = pd.DataFrame([
        fit(main, 'M1_main'),
        fit(sensitivity, 'M2_attention_pass'),
        fit(main, 'M3_topic_adjustment', FORMULA + ' + C(topic)'),
    ])
    lines = [
        'TF-A5 | Aggregate results',
        'March selection by UTC month; model/cohort identity not independently established.',
        f'Main n={len(main)}; attention sensitivity n={len(sensitivity)}.',
        f'Zero magnitude: {int(main["magnitude"].eq(0).sum())}.',
        f'Spearman rho={rho.statistic:.8g}; p(two-sided)={rho.pvalue:.8g}.',
        'Primary inference: M1 confidence coefficient; M2/M3 sensitivity only.',
        f'Formula: {FORMULA}',
        'M3 adds C(topic). Confidence/belief centered at 50 and divided by 10.',
        'HC3 t-based 95% intervals; no automatic removal of influential points.',
        '', descriptive.to_string(index=False, float_format=lambda x: f'{x:.6g}'),
        '', models.to_string(index=False, float_format=lambda x: f'{x:.8g}'),
        '', 'Association, not causation or direct measurement of cognitive bias.',
        'No individual values exported. Results local; authorization not established by this script.',
    ]
    out.mkdir(parents=True, exist_ok=True)
    descriptive.to_csv(out / 'descriptive.csv', index=False)
    models.to_csv(out / 'models.csv', index=False)
    plot_aggregates(main, out)
    report = '\n'.join(lines) + '\n'
    (out / 'analysis_summary.txt').write_text(report, encoding='utf-8')
    print(report)


def main():
    """Verify exact dataset identity, then analyze the minimal column set."""
    os.umask(0o077)
    raw = DATA.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == SHA256, 'Dataset identity mismatch')
    df = pd.read_csv(io.BytesIO(raw), usecols=COLUMNS, dtype=str, keep_default_na=False)
    analyze(prepare(df), OUT)
    require(hashlib.sha256(DATA.read_bytes()).hexdigest() == SHA256, 'Original changed')
    print('Original SHA-256 preserved: YES')
    print('STATUS: ANALYSIS EXECUTED (not ethical or scientific approval)')


if __name__ == '__main__':
    main()
