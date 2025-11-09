import pandas as pd
from src.logger import logger

def load_csv(path):
    try:
        df = pd.read_csv(path)
        logger.info(f'Loaded CSV {path} ({len(df)} rows)')
        return df
    except Exception as e:
        logger.error(f'Failed to load CSV {path}: {e}')
        raise
