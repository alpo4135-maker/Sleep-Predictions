import pandas as pd

def load_data(path='factor_table.csv'):
    data = pd.read_csv(path)
    if data.duplicated(['factor','level']).any():
        raise ValueError('Duplicate factor levels')
    if not data.poor_sleep_pct.between(0,100).all():
        raise ValueError('Percentages must be between 0 and 100')
    return data
