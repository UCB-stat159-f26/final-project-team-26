"""Cleaning functions for the BPD Calls for Service data."""
import pandas as pd

def to_local_time(df, col="CreateDatetime"):
    """Convert UTC timestamps to Berkeley time and add time features.
    
    Parameters
    ----------
    df : pandas.DataFrame
        Calls for service dataset containing a UTC timestamp column.
    col : str, default "CreateDatetime"
        Name of the column holding the UTC call timestamps.

    Returns
    -------
    pandas.DataFrame
        Copy of the input with added hour, weekday (0 = Monday),
        month, year, and season columns based on Berkeley local time.
        Timestamps that cannot be parsed produce missing values.
    """
    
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
    """Turn priority labels like 'Level 2' into short labels like 'P2'.
    
    Parameters
    ----------
    priority : pandas.Series
        Priority labels written as text, such as "Level 2".

    Returns
    -------
    pandas.Series
        Shortened priority labels such as "P2". Labels that do not
        match the "Level <digit>" pattern become missing values.
    """
    
    digit = priority.str.extract(r"^Level (\d)", expand=False)
    return "P" + digit

def build_outcome_flags(df, col="Dispositions"):
    """Add report_created: 1 if a report or case was written, else 0.
    
    Parameters
    ----------
    df : pandas.DataFrame
        Calls for service dataset containing a disposition column.
    col : str, default "Dispositions"
        Name of the column holding the comma-separated disposition
        tags for each call.

    Returns
    -------
    pandas.DataFrame
        Copy of the input with an added report_created column. It is
        1 if the dispositions include a primary case, incident
        report, or arrest only, and 0 otherwise. It is missing when
        the call has no disposition recorded.
    """
    
    out = df.copy()
    is_report = out[col].str.contains("Primary Case|Incident Report|Arrest only", na=False)
    out["report_created"] = is_report.astype(float).where(out[col].notna())
    return out

def drop_rows(df):
    """Drop online reports and calls with no outcome.

    Parameters
    ----------
    df : pandas.DataFrame
        Calls for service dataset containing the Source column and
        the report_created column from build_outcome_flags().

    Returns
    -------
    pandas.DataFrame
        Calls with online reports and calls missing a report_created
        value removed, with the index reset.
    """
    
    keep = (df["Source"] != "OnLine") & df["report_created"].notna()
    return df[keep].reset_index(drop=True)

def group_call_types(call_type, n=30):
    """Keep the n most common call types and label the rest 'Other'.

    Parameters
    ----------
    call_type : pandas.Series
        Call type labels for each call.
    n : int, default 30
        Number of most common call types to keep.

    Returns
    -------
    pandas.Series
        Call type labels where the n most common types are kept, all
        other types are labeled "Other", and the "CFS " prefix is
        removed from every label.
    """
    
    top = call_type.value_counts().head(n).index
    return call_type.where(call_type.isin(top), "Other").str.replace("CFS ", "", regex=False)
    
