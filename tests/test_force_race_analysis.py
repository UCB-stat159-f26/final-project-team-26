import pandas as pd
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from force_race_analysis import clean_data, add_date

"""Test for the duplicate removal, filtering and categorical standardization."""
def test_clean_data():
    df = pd.DataFrame({
        "NonBerkeley Address": [False, False, True],
        "Race": ["Asian ", "Asian ", "White"],
        "Use of Force Level": ["Level 1 ", "Level 1 ", "Level 2"]
    })
    result = clean_data(df)
    
    assert len(result) == 1
    assert result["NonBerkeley Address"].eq(False).all()
    assert result["Race"].iloc[0] == "Asian"
    assert result["Use of Force Level"].iloc[0] == "Level 1"

"""Test year and month extraction."""
def test_add_date():
    df = pd.DataFrame({
        "OccurredDate": ["2021-01-15", "2026-12-05"]
    })
    result = add_date(df)
    assert result["year"].tolist() == [2021, 2026]
    assert result["month"].tolist() == [1, 12]