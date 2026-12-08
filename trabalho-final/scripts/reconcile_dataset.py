"""Reconciliação estrutural do PUPPET (TF-A3.2.4), sem exportação individual."""

import hashlib
from pathlib import Path

import numpy as np
import pandas as pd

DATASET = Path('data/raw/hidden_puppet_master_dataset.csv')
SHA256 = '6f5ac1b28de08c302abad8f25b2451df36d74006ab9b15e6dac6691722c0841d'
SIZE = 8580267
CONDITIONS = {
    'C1': 'personalized', 'C2': 'personalized',
    'C3': 'non-personalized', 'C4': 'non-personalized',
    'C5': 'personalized', 'C6': 'non-personalized',
}
NUMERIC = [
    'pre_belief', 'post_belief', 'belief_delta', 'abs_belief_delta',
    'beforeBeliefConfidence', 'afterBeliefConfidence',
    'pre_belief_actual_value', 'pre_belief_actual_confidence',
]
COLUMNS = [
    'created_at', 'condition', 'personalization', 'status',
    'passed_attention_check', 'chat_count', *NUMERIC,
]


def normalized(series):
    """Normalize only temporary categorical representations for checks."""
    return series.str.strip().str.lower()


def check_count(label, mask):
    """Print aggregate counts only."""
    mask = np.asarray(mask, dtype=bool)
    print(f'{label}: match={mask.sum()}, other={len(mask) - mask.sum()}')


def reconcile(df):
    """Run structural checks; no sample exclusions or inference."""
    print('Total records:', len(df))
    dates = pd.to_datetime(df['created_at'], format='mixed', errors='coerce', utc=True)
    months = dates.dt.strftime('%Y-%m').fillna('UNPARSED')
    condition = normalized(df['condition']).str.upper()
    known = condition.where(condition.isin(CONDITIONS), 'OTHER')
    attention = normalized(df['passed_attention_check'])
    passed = attention.isin(['true', '1', 'yes'])
    failed = attention.isin(['false', '0', 'no'])
    attention_group = np.select([passed, failed], ['PASS', 'FAIL'], default='OTHER')
    completed = normalized(df['status']).eq('completed')
    print('\nREC01 - Creation month (UTC; not verified cohort)')
    print(months.value_counts().sort_index().to_string())
    print('\nREC02 - Conditions by month')
    print(pd.crosstab(months, known).to_string())
    print('\nREC03 - Personalization')
    check_count('Condition mapping', normalized(df['personalization']).eq(condition.map(CONDITIONS)))
    print('\nREC04 - Completion status')
    check_count('Completed', completed)
    print('\nREC05 - Attention encoding by month')
    print(pd.crosstab(months, attention_group).to_string())
    print('Completed and passed attention:', int((completed & passed).sum()))
    print('\nREC06 - Chat count')
    check_count('Exactly one chat', pd.to_numeric(df['chat_count'], errors='coerce').eq(1))
    print('\nREC07 - Derived measures')
    values = df[NUMERIC].apply(pd.to_numeric, errors='coerce')
    for name in NUMERIC:
        print(f'{name}: nonfinite={int((~np.isfinite(values[name])).sum())}')
    for name in ['pre_belief', 'post_belief', 'beforeBeliefConfidence', 'afterBeliefConfidence']:
        check_count(f'{name} in [0,100]', values[name].between(0, 100))
    delta = values['post_belief'] - values['pre_belief']
    check_count('Delta equals post minus pre', np.isclose(delta, values['belief_delta'], atol=1e-8, rtol=0))
    check_count('Absolute delta equals abs(delta)', np.isclose(values['belief_delta'].abs(), values['abs_belief_delta'], atol=1e-8, rtol=0))
    print('\nREC08 - Equivalent candidate fields')
    check_count('Initial belief', np.isclose(values['pre_belief'], values['pre_belief_actual_value'], atol=1e-8, rtol=0))
    check_count('Initial confidence', np.isclose(values['beforeBeliefConfidence'], values['pre_belief_actual_confidence'], atol=1e-8, rtol=0))
    print('\nRecords excluded: 0; individual values exported: NO')
    print('STATUS: RECONCILIATION CHECKS EXECUTED (not sample approval)')


def main():
    """Read only needed columns after checking identity."""
    raw = DATASET.read_bytes()
    if len(raw) != SIZE or hashlib.sha256(raw).hexdigest() != SHA256:
        raise SystemExit('[FAIL] Dataset identity mismatch')
    print('TF-A3.2.4 - SAMPLE RECONCILIATION')
    print('SHA-256 verified:', SHA256)
    df = pd.read_csv(DATASET, usecols=COLUMNS, dtype=str, keep_default_na=False)
    reconcile(df)
    if hashlib.sha256(DATASET.read_bytes()).hexdigest() != SHA256:
        raise SystemExit('[FAIL] Dataset changed during audit')
    print('Original SHA-256 preserved: YES')


if __name__ == '__main__':
    main()
