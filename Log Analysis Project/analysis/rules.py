# analysis/rules.py
import pandas as pd

def detect_suspicious_computers(auth_df: pd.DataFrame, failure_threshold: int) -> tuple:
    failed_logins = auth_df[auth_df['status'] == 'Failure']
    suspicious_comp_counts = failed_logins['src_comp'].value_counts()
    suspicious_comps_list = suspicious_comp_counts[suspicious_comp_counts > failure_threshold].index.tolist()
    return suspicious_comps_list, suspicious_comp_counts

def correlate_with_red_team(redteam_df: pd.DataFrame, suspicious_comps: list) -> pd.DataFrame:
    confirmed_detections = redteam_df[redteam_df['src_comp'].isin(suspicious_comps)]
    return confirmed_detections