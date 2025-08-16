import pandas as pd

def load_data(path: str) -> pd.DataFrame:
    raw_data = pd.read_csv(path, encoding='latin-1')
    raw_data['Premiere'] = pd.to_datetime(raw_data['Premiere'], format='mixed')
    raw_data['Weekday'] = raw_data['Premiere'].dt.day_name()
    raw_data['Month'] = raw_data['Premiere'].dt.month_name()
    raw_data['Year'] = raw_data['Premiere'].dt.year
    return raw_data
