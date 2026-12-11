"""Functions for analyzing Berkeley pd use of force data."""

import pandas as pd

def clean_data(df):
    """Clean the use of force dataset by dropping the exact duplicates, filtering
    Berkeley address records, and removing leading whitespace from the race and the use
    of force level labels.
    
     Parameters
    ----------
    df: pandas.Dataframe
        Use of force dataset with "NonBerkeley Address", "Race", and "Use of Force
        Columns"

     Returns
    ----------
    df: pandas.DataFrame
        Cleaned use of force dataset with a reset index  """
    drop = df.copy()
    drop = drop.drop_duplicates()
    drop = drop[drop["NonBerkeley Address"] == False]
    drop["Race"] = drop["Race"].str.strip()
    drop["Use of Force Level"] = drop["Use of Force Level"].str.strip()

    return drop.reset_index(drop=True)


def add_date(df, col='OccurredDate'):
    
    """Extract the year and month from the occurence dates to datetime formatting in
        order to conduct temporal analysis. 
     Parameters
    ----------
    df: pandas.Dataframe
        Use of force dataset with occurrence dates
    col: str, "OccuredDate" as default
        Name of the date column

     Returns
    ----------
    df: pandas.DataFrame
        Dataset with converted datetime column + additional yr and month columns. """
    date=df.copy()
    date[col] = pd.to_datetime(date[col], errors="coerce")
    date["year"] = date[col].dt.year
    date["month"] = date[col].dt.month
    
    return date