import pandas as pd
from sklearn.ensemble import IsolationForest

def read_logs_to_df(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, comment='#')
    if 'timestamp' in df.columns:
        df['timestamp'] = pd.to_datetime(df['timestamp'])
    else:

        df.columns = ['timestamp','level','service','ip','message']
        df['timestamp'] = pd.to_datetime(df['timestamp'])
    df['date'] = df['timestamp'].dt.date
    df['hour'] = df['timestamp'].dt.hour
    df['minute'] = df['timestamp'].dt.minute
    level_map = {'INFO': 0, 'WARNING': 1, 'ERROR': 2}
    df['level_num'] = df['level'].map(level_map).fillna(0).astype(int)
    return df

def aggregate_by_window(df: pd.DataFrame, window='1T') -> pd.DataFrame:
    df = df.set_index('timestamp')
    count = df['level'].resample(window).count().rename('count')
    errors = df[df['level'] == 'ERROR']['level'].resample(window).count().rename('errors')
    uniq_ips = df['ip'].resample(window).nunique().rename('uniq_ips')
    agg = pd.concat([count, errors, uniq_ips], axis=1).fillna(0)
    return agg.reset_index()

def aggregate_from_file(path: str, window='1T') -> pd.DataFrame:
    df = read_logs_to_df(path)
    return aggregate_by_window(df, window=window)

def detect_anomalies(agg_df: pd.DataFrame, contamination=0.05) -> pd.DataFrame:
    features = agg_df[['count','errors','uniq_ips']].values
    if len(features) < 3:
        agg_df['anomaly'] = False
        agg_df['anomaly_score'] = 0.0
        return agg_df
    model = IsolationForest(contamination=contamination, random_state=42)
    model.fit(features)
    preds = model.predict(features)
    agg_df['anomaly'] = preds == -1
    scores = model.decision_function(features)
    agg_df['anomaly_score'] = -scores
    return agg_df
