"""Cleaning functions for the BPD Calls for Service data."""
import pandas as pd

def to_local_time(df, col="CreateDatetime"):
    """Convert UTC timestamps to Berkeley time and add time features"""
    out = df.copy()
    local = pd.to_datetime(out[col], utc=True, errors="coerce")
    local = local.dt.tz_convert("America/Los_Angeles")
    out["hour"] = local.dt.hour
    out["weekday"] = local.dt.day_of_week
    out["month"] = local.dt.month
    out["year"] = local.dt.year
    out["season"] = ((out["month"] % 12) // 3).map(
        {0: "Winter", 1: "Spring", 2: "Summer", 3: "Fall"})
    return out

def clean_priority(priority):
    """Turn priority labels like 'Level 2' into short labels like 'P2'"""
    digit = priority.str.extract(r"^Level (\d)", expand=False)
    return "P" + digit

def build_outcome_flags(df, col="Dispositions"):
    """Add report_created: 1 if a report or case was written, else 0"""
    out = df.copy()
    is_report = out[col].str.contains("Primary Case|Incident Report|Arrest only", na=False)
    out["report_created"] = is_report.astype(float).where(out[col].notna())
    return out

def drop_columns(df):
    """Drop online reports and calls with no outcome"""
    keep = (df["Source"] != "OnLine") & df["report_created"].notna()
    return df[keep].reset_index(drop=True)

def group_call_types(call_type, n=30):
    """Keep the n most common call types and label the rest 'Other'"""
    top = call_type.value_counts().head(n).index
    return call_type.where(call_type.isin(top), "Other").str.replace("CFS ", "", regex=False)
    