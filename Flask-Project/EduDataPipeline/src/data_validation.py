import pandas as pd
from src.logger import logger

def validate_data(df):
    expected = ['name','email','age','department','grade']
    for col in expected:
        if col not in df.columns:
            df[col] = None
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].str.strip()
    if 'email' in df.columns:
        df['email'] = df['email'].str.lower()
    if 'age' in df.columns:
        df['age'] = pd.to_numeric(df['age'], errors='coerce').astype('Int64')
    if 'email' in df.columns:
        df = df.drop_duplicates(subset=['email'], keep='last')
    logger.info(f'Validated data ({len(df)} rows)')
    return df
