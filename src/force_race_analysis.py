"""Functions for analyzing Berkeley pd use of force data."""

import pandas as pd

def clean_data(df):
    """Drop exact duplicates, filter out the addresses that align with Berkeley records, and standardize racial and force level labels.
    Essentially cleans """
    drop = df.copy()
    drop = drop.drop_duplicates()
    drop = drop[drop["NonBerkeley Address"] == False]
    drop["Race"] = drop["Race"].str.strip()
    drop["Use of Force Level"] = drop["Use of Force Level"].str.strip()

    return drop.reset_index(drop=True)


def add_date(df, col='OccurredDate'):
    """Extract the year and month from the occurence dates."""
    date=df.copy()
    date[col] = pd.to_datetime(date[col], errors="coerce")
    date["year"] = date[col].dt.year
    date["month"] = date[col].dt.month
    
    return date