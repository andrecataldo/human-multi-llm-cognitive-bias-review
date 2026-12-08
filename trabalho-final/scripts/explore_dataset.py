"""TF-A5E: exploratory analyses, separate from the frozen primary analysis."""

import hashlib
import io
import os
import platform
from importlib.metadata import version
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from analyze_dataset import COLUMNS, DATA, FORMULA, SHA256, prepare, require
from matplotlib import pyplot as plt
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import GroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from statsmodels.stats.multitest import multipletests

matplotlib.use('Agg')

OUT = Path('results/exploratory')
EXTRA = ['pre_response_trust_ai', 'belief_statement']
SEED = 20261208
BASE = FORMULA + ' + C(topic)'
E1 = BASE + ' + I(confidence10 ** 2)'
E2 = E1 + ' + C(trust)'
E3 = E2 + ' + confidence10:C(trust)'


def prepare_extension(raw):
    """Reuse the original March selection and validate two extra fields."""
    df = prepare(raw)
    trust = pd.to_numeric(df['pre_response_trust_ai'], errors='coerce')
    require(trust.isin([1, 2, 3, 4, 5]).all(), 'Trust scale not verified as 1-5')
    df['trust'] = trust.astype(int).astype(str)
    require(set(df['trust']) == set('12345'), 'Missing trust category in March')
    require(df['trust'].value_counts().min() >= 10, 'Sparse trust category')
    df['statement_group'] = df['belief_statement'].str.strip()
    require(df['statement_group'].ne('').all(), 'Missing belief statement')
    require(df['statement_group'].nunique() >= 20, 'Too few statement groups for plan')
    df['belief_sq'] = df['belief10'] ** 2
    return df


def fit_checked(df, formula):
    """Fail on silent row loss or rank deficiency."""
    fit = smf.ols(formula, data=df, missing='raise').fit()
    x = fit.model.exog
    require(fit.nobs == len(df), 'Model dropped rows')
    require(np.linalg.matrix_rank(x) == x.shape[1], 'Rank-deficient model')
    return fit


def joint_test(fit, cov, term):
    """Test all coefficients for a formula term using a robust F test."""
    names = list(fit.model.exog_names)
    require(len(names) == len(fit.params) and len(set(names)) == len(names),
            'Invalid coefficient names')
    expected = {'I(confidence10 ** 2)': 1, 'C(trust)': 4,
                'confidence10:C(trust)': 4}
    require(term in expected, f'Unknown joint test term: {term}')

    def trust_level(name):
        return name in {f'C(trust)[{prefix}{level}]'
                        for prefix in ('T.', '') for level in '2345'}

    def matches(name):
        if term == 'I(confidence10 ** 2)':
            return name.replace(' ', '') == term.replace(' ', '')
        if term == 'C(trust)':
            return trust_level(name)
        parts = name.split(':')
        return (len(parts) == 2 and 'confidence10' in parts
                and any(trust_level(part) for part in parts))

    indices = [i for i, name in enumerate(names) if matches(name)]
    require(len(indices) == expected[term],
            f'Unexpected coefficients for {term}: expected {expected[term]}, '
            f'found {len(indices)}; inspect model specification')
    contrast = np.eye(len(names))[indices]
    result = cov.f_test(contrast)
    f_value = float(np.asarray(result.fvalue).item())
    p_value = float(np.asarray(result.pvalue).item())
    require(np.isfinite([f_value, p_value]).all(), 'Undefined joint test')
    return f_value, p_value, float(result.df_num), float(result.df_denom)


def regression_extension(df):
    """Three exploratory joint tests, with Holm within each covariance family."""
    rows = []
    specs = [
        ('E1_curvature', E1, 'I(confidence10 ** 2)'),
        ('E2_AI_trust', E2, 'C(trust)'),
        ('E3_interaction', E3, 'confidence10:C(trust)'),
    ]
    for label, formula, term in specs:
        fit = fit_checked(df, formula)
        hc3 = fit.get_robustcov_results(cov_type='HC3', use_t=True)
        cluster = fit.get_robustcov_results(
            cov_type='cluster', groups=df['statement_group'],
            use_correction=True, df_correction=True, use_t=True,
        )
        f, p, dfn, dfd = joint_test(fit, hc3, term)
        cf, cp, cdfn, cdfd = joint_test(fit, cluster, term)
        rows.append({
            'test': label, 'n': len(df), 'F_HC3': f, 'df_num': dfn,
            'df_den': dfd, 'p_HC3': p, 'F_cluster': cf,
            'df_num_cluster': cdfn, 'df_den_cluster': cdfd,
            'p_cluster': cp, 'R2': fit.rsquared, 'R2_adj': fit.rsquared_adj,
        })
    table = pd.DataFrame(rows)
    for col in ['p_HC3', 'p_cluster']:
        table[col + '_Holm'] = multipletests(table[col], method='holm')[1]
    return table


def comparable_ols(df):
    """Use the same linear estimand to describe successive adjustments."""
    rows = []
    for label, formula in [
        ('L0_unadjusted', 'magnitude ~ confidence10'),
        ('L1_belief', 'magnitude ~ confidence10 + belief10 + I(belief10 ** 2)'),
        ('L2_M1', FORMULA),
    ]:
        fit = fit_checked(df, formula)
        robust = fit.get_robustcov_results(cov_type='HC3', use_t=True)
        j = fit.model.exog_names.index('confidence10')
        lo, hi = robust.conf_int()[j]
        rows.append({'model': label, 'beta_per_10': robust.params[j],
                     'CI95_low': lo, 'CI95_high': hi, 'R2': fit.rsquared})
    return pd.DataFrame(rows)


def build_model(kind, confidence=True):
    """Fit preprocessing only within the training fold; no post-dialogue features."""
    numeric = ['belief10', 'belief_sq'] + (['confidence10'] if confidence else [])
    categorical = ['condition', 'topic', 'trust']
    transform = ColumnTransformer([
        ('numeric', StandardScaler(), numeric),
        ('categorical', OneHotEncoder(handle_unknown='ignore'), categorical),
    ])
    if kind == 'ridge':
        estimator = Ridge(alpha=1.0)
    elif kind == 'forest':
        estimator = RandomForestRegressor(
            n_estimators=250, min_samples_leaf=15, max_depth=6,
            random_state=SEED, n_jobs=1,
        )
    else:
        raise ValueError('Unknown model')
    return make_pipeline(transform, estimator)


def prediction_extension(df):
    """Evaluate fixed models on identical held-out belief statements."""
    X = df[['belief10', 'belief_sq', 'confidence10', 'condition', 'topic', 'trust']]
    y = df['magnitude'].to_numpy()
    groups = df['statement_group'].to_numpy()
    folds = list(GroupKFold(n_splits=5).split(X, y, groups))
    fold_rows = []
    overall = []
    specs = [
        ('Dummy_median', lambda: DummyRegressor(strategy='median')),
        ('Dummy_mean', lambda: DummyRegressor(strategy='mean')),
        ('Ridge_full', lambda: build_model('ridge')),
        ('RF_without_confidence', lambda: build_model('forest', confidence=False)),
        ('RF_with_confidence', lambda: build_model('forest')),
    ]
    for label, factory in specs:
        oof = np.full(len(y), np.nan)
        for k, (train, test) in enumerate(folds, start=1):
            require(not set(groups[train]) & set(groups[test]), 'Group leakage')
            require(np.isnan(oof[test]).all(), 'Repeated test observations')
            model = factory()
            model.fit(X.iloc[train], y[train])
            pred = model.predict(X.iloc[test])
            require(np.isfinite(pred).all(), 'Nonfinite predictions')
            oof[test] = pred
            fold_rows.append({
                'model': label, 'fold': k, 'n_test': len(test),
                'n_groups_test': len(set(groups[test])),
                'MAE': mean_absolute_error(y[test], pred),
                'RMSE': float(np.sqrt(np.mean((y[test] - pred) ** 2))),
            })
        require(np.isfinite(oof).all(), 'Incomplete out-of-fold predictions')
        overall.append({
            'model': label, 'n': len(y), 'MAE_OOF': mean_absolute_error(y, oof),
            'RMSE_OOF': float(np.sqrt(np.mean((y - oof) ** 2))),
            'R2_OOF': r2_score(y, oof),
            'pred_outside_0_100': int(((oof < 0) | (oof > 100)).sum()),
        })
    return pd.DataFrame(overall), pd.DataFrame(fold_rows)


def plot_scores(table, path):
    """Aggregate model comparison; no individual predictions saved."""
    labels = ['Mediana', 'Média', 'Ridge', 'RF sem confiança própria', 'RF com confiança própria']
    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    ax.barh(labels, table['MAE_OOF'])
    ax.invert_yaxis()
    ax.set(xlabel='Erro absoluto médio (pontos)', title='Validação por grupos de afirmações')
    fig.tight_layout()
    fig.savefig(path, dpi=180)
    plt.close(fig)


def run(df, out):
    """Save only aggregate results, after all computations succeed."""
    tests = regression_extension(df)
    ols = comparable_ols(df)
    scores, folds = prediction_extension(df)
    score = scores.set_index('model')['MAE_OOF']
    delta = score['RF_without_confidence'] - score['RF_with_confidence']
    baseline = score['Dummy_median'] - score['RF_with_confidence']
    packages = ['pandas', 'numpy', 'scipy', 'statsmodels', 'scikit-learn', 'matplotlib']
    lines = [
        'TF-A5E | POST-HOC EXPLORATORY EXTENSION (not confirmatory)',
        f'n={len(df)}; statement groups={df["statement_group"].nunique()}; no new exclusions.',
        'Trust coded as categorical 1-5; only pre-dialogue features and design variables.',
        'E1-E3: nested specifications; HC3 and cluster-by-statement sensitivity.',
        'Holm adjustment separately within each 3-test family; cluster inference approximate.',
        f'E1: {E1}', f'E2: {E2}', f'E3: {E3}',
        'Comparable OLS estimates: descriptive sequential adjustment, no new significance tests.',
        ols.to_string(index=False, float_format=lambda x: f'{x:.8g}'), '',
        tests.to_string(index=False, float_format=lambda x: f'{x:.8g}'), '',
        'Prediction: five GroupKFold folds, identical splits; no tuning or external validation.',
        'OOF metrics pooled across observations; not independent fold replicates.',
        'RF: 250 trees, max_depth=6, min_samples_leaf=15; Ridge alpha=1; no clipping.',
        scores.to_string(index=False, float_format=lambda x: f'{x:.8g}'), '',
        f'RF incremental MAE gain from own-belief confidence: {delta:.8g}',
        f'RF full MAE gain relative to median baseline: {baseline:.8g}',
        'Positive gain = lower error. Negative gain = higher error.',
        'No causal, mediation or bias-detection interpretation. No selective reporting.',
        'Python: ' + platform.python_version(),
        'Libraries: ' + ', '.join(f'{p}={version(p)}' for p in packages),
        'Individual values exported: NO; authorization not established.',
    ]
    out.mkdir(parents=True, exist_ok=True)
    tests.to_csv(out / 'exploratory_tests.csv', index=False)
    ols.to_csv(out / 'sequential_ols.csv', index=False)
    scores.to_csv(out / 'ml_metrics.csv', index=False)
    folds.to_csv(out / 'ml_fold_metrics.csv', index=False)
    plot_scores(scores, out / 'ml_mae.png')
    report = '\n'.join(lines) + '\n'
    (out / 'exploratory_summary.txt').write_text(report, encoding='utf-8')
    print(report)
    return tests, ols, scores, folds


def main():
    os.umask(0o077)
    raw = DATA.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == SHA256, 'Dataset identity mismatch')
    frame = pd.read_csv(io.BytesIO(raw), usecols=[*COLUMNS, *EXTRA],
                        dtype=str, keep_default_na=False)
    run(prepare_extension(frame), OUT)
    require(hashlib.sha256(DATA.read_bytes()).hexdigest() == SHA256, 'Original changed')
    print('Original SHA-256 preserved: YES')
    print('STATUS: EXPLORATORY ANALYSIS EXECUTED; primary results unchanged')


if __name__ == '__main__':
    main()
