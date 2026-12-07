"""Tests for BPD crime analysis functions."""

import pandas as pd
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from crime_trend_analysis import (
    classify_crime,
    clean_crime_data,
    aggregate_crime,
    normalize_crime
)


def test_classify_violent():
    assert classify_crime("Assault/Battery Felony") == "Violent"
    assert classify_crime("Homicide") == "Violent"


def test_classify_nonviolent():
    assert classify_crime("Vandalism") == "Nonviolent"
    assert classify_crime("Vehicle Stolen") == "Nonviolent"


def test_classify_unknown():
    assert classify_crime("Disturbance") == "Unclassified"
    assert classify_crime(None) == "Unclassified"


def test_clean_crime_data():
    df = pd.DataFrame({
        "Case_Number": [1, 1, 2, 3, 4, 5],
        "Occurred_Datetime": [
            "2020-05-01",
            "2020-05-01",
            "2021-05-01",
            "2026-05-01",
            "invalid",
            "2020-05-01"
        ],
        "Incident_Type": [
            "Robbery",
            "Robbery",
            "Vandalism",
            "Homicide",
            "Robbery",
            "Robbery"
        ],
        "City": [
            "BERKELEY",
            "BERKELEY",
            "OAKLAND",
            "BERKELEY",
            "BERKELEY",
            "OAKLAND"
        ]
    })

    result = clean_crime_data(df)

    assert len(result) == 1
    assert result["Year"].tolist() == [2020]


def test_aggregate_crime():
    df = pd.DataFrame({
        "Year": [2016, 2016, 2016, 2017],
        "Crime_Category": [
            "Violent",
            "Violent",
            "Nonviolent",
            "Violent"
        ]
    })

    result = aggregate_crime(df)

    assert result.loc[2016, "Violent"] == 2
    assert result.loc[2016, "Nonviolent"] == 1
    assert result.loc[2017, "Violent"] == 1
    assert result.loc[2017, "Nonviolent"] == 0


def test_normalize_crime():
    annual = pd.DataFrame({
        "Violent": [100, 150],
        "Nonviolent": [200, 180]
    }, index=[2016, 2017])

    result = normalize_crime(annual)

    assert result.loc[2016, "Violent"] == 100
    assert result.loc[2016, "Nonviolent"] == 100
    assert result.loc[2017, "Violent"] == 150
    assert result.loc[2017, "Nonviolent"] == 90


def test_normalize_zero_baseline():
    annual = pd.DataFrame({
        "Violent": [0, 10]
    }, index=[2016, 2017])

    with pytest.raises(ValueError):
        normalize_crime(annual)