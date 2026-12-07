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
    """Classify an incident type (str) and return its category (str)."""
    if pd.isna(incident_type):
        return "Unclassified"
    if incident_type in VIOLENT_CRIMES:
        return "Violent"
    elif incident_type in NONVIOLENT_CRIMES:
        return "Nonviolent"
    else:
        return "Unclassified"


def clean_crime_data(df, start_year=2016, end_year=2025):
    """Return a cleaned DataFrame of unique classified crime cases."""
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
    """Return a DataFrame of annual case counts by crime category."""
    return (
        df.groupby(["Year", "Crime_Category"])
        .size()
        .unstack(fill_value=0)
        .sort_index()
    )


def normalize_crime(annual, base_year=2016):
    """Return a DataFrame of crime counts indexed to the baseline year."""
    baseline = annual.loc[base_year]

    if (baseline <= 0).any():
        raise ValueError("Baseline counts must be positive.")

    return annual.div(baseline) * 100