import pandas as pd



def load_data(file_path):
    if file_path.endswith(".csv"):
        df = pd.read_csv(file_path)

    elif file_path.endswith(".xlsx"):
        df = pd.read_excel(file_path)

    else:
        raise ValueError("Unsupported file format")
    df.columns = df.columns.str.strip()
    df.columns = df.columns.str.lower()
    df.columns = df.columns.str.replace("\n", "", regex=False)
    df.columns = df.columns.str.replace("\r", "", regex=False)
    return df


def get_basic_metrics(df):
    total_alerts = len(df)
    critical_alerts = len(df[df["severity"].str.lower() == "critical"])
    high_alerts = len(df[df["severity"].str.lower() == "high"])

    return total_alerts, critical_alerts, high_alerts


def group_incidents(df):
    incident_df = (
        df.groupby(["user", "source_ip", "host", "event_type"])
        .size()
        .reset_index(name="alert_count")
    )
    return incident_df


def calculate_workload_reduction(df, incident_df):
    raw_alerts = len(df)
    grouped_incidents = len(incident_df)

    reduction = ((raw_alerts - grouped_incidents) / raw_alerts) * 100

    return raw_alerts, grouped_incidents, reduction