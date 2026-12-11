"""Cleaning and analysis functions for BPD crime data."""

import pandas as pd


VIOLENT_CRIMES = [
    "Homicide",
    "Robbery",
    "Assault/Battery Felony",
    "Assault/Battery Misdemeanor",
    "Sexual Assault Felony",
    "Sexual Assault Misdemeanor",
    "Sexual Assault Juvenile",
    "Domestic violence",
    "Kidnapping"
]

NONVIOLENT_CRIMES = [
    "Theft Misdemeanor (Under $950)",
    "Theft Felony (over $950)",
    "Burglary Auto",
    "Burglary Residential",
    "Burglary Commercial",
    "Vehicle Stolen",
    "Theft from Auto",
    "Theft from Person",
    "Fraud/Forgery",
    "Identity Theft",
    "Vandalism",
    "Narcotics Violation"
]


def classify_crime(incident_type):
      """Classify a reported crime incident by its offense description.

    Parameters
    ----------
    incident_type : str or missing value
        Reported offense description from the crime dataset.

    Returns
    -------
    str
        Violent, Nonviolent, or Unclassified."""
    if pd.isna(incident_type):
        return "Unclassified"
    if incident_type in VIOLENT_CRIMES:
        return "Violent"
    elif incident_type in NONVIOLENT_CRIMES:
        return "Nonviolent"
    else:
        return "Unclassified"


def clean_crime_data(df, start_year=2016, end_year=2025):
     """Clean and filter reported crime cases within Berkeley.

    Parameters
    ----------
    df : pandas.DataFrame
        Raw crime dataset containing occurrence dates, incident
        types, city names, and case numbers.
    start_year : int
        First year included in the analysis.
    end_year : int
        Last year included in the analysis.

    Returns
    -------
    pandas.DataFrame
        Cleaned crime records with standardized years and crime
        classifications, excluding unclassified incidents,
        missing case numbers, and duplicate case-category-year
        combinations."""
    copy = df.copy()

    dates = pd.to_datetime(copy["Occurred_Datetime"], utc=True, errors="coerce")

    copy["Year"] = dates.dt.tz_convert("America/Los_Angeles").dt.year

    copy["Crime_Category"] = copy["Incident_Type"].apply(classify_crime)

    contain = (
        copy["Year"].between(start_year, end_year)
        & (copy["Crime_Category"] != "Unclassified")
        & (copy["City"].str.strip().str.upper() == "BERKELEY")
    )

    copy = copy[contain].dropna(subset=["Case_Number"])

    copy = copy.drop_duplicates(subset=["Case_Number", "Crime_Category", "Year"])

    copy["Year"] = copy["Year"].astype(int)

    return copy.reset_index(drop=True)


def aggregate_crime(df):
     """Aggregate reported crime counts annually by crime category.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned crime dataset containing Year and Crime_Category
        columns.

    Returns
    -------
    pandas.DataFrame
        Annual crime counts indexed by year, with crime
        categories as columns."""
    return (
        df.groupby(["Year", "Crime_Category"])
        .size()
        .unstack(fill_value=0)
        .sort_index()
    )


def normalize_crime(annual, base_year=2016):
    """Normalize annual crime counts relative to a baseline year.

    Parameters
    ----------
    annual : pandas.DataFrame
        Annual crime counts indexed by year, with crime
        categories as columns.
    base_year : int
        Reference year used to normalize crime counts to 100.

    Returns
    -------
    pandas.DataFrame
        Normalized annual crime counts for each crime category.

    Raises
    ------
    ValueError
        If any baseline crime count is zero or negative.
    KeyError
        If the baseline year is not present in the DataFrame."""
    baseline = annual.loc[base_year]

    if (baseline <= 0).any():
        raise ValueError("Baseline counts must be positive.")

    return annual.div(baseline) * 100