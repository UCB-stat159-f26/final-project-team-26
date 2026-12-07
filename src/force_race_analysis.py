"""Functions for analyzing Berkeley pd use of force data."""

import pandas as pd

def clean_force_data(df):
    """Drop exact duplicates, filter out the addresses that align with Berkeley records, and standardize racial and force level labels."""
    drop = df.copy()
    drop = drop.drop_duplicates()
    drop = drop[drop["NonBerkeley Address"] == False]
    drop["Race"] = drop["Race"].str.strip()
    drop["Use of Force Level"] = drop["Use of Force Level"].str.strip()

    return drop.reset_index(drop=True)