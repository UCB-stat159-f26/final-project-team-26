import pandas as pd
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from calls_outcome_analysis import (
    to_local_time,
    clean_priority,
    build_outcome_flags,
    drop_rows,
    group_call_types)

from calls_outcome_analysis import (
    to_local_time,
    clean_priority,
    build_outcome_flags,
    drop_rows,
    group_call_types)

def test_daylight_savings():
    # Check that the time conversion function can handle daylight savings
    df = pd.DataFrame({"CreateDatetime": ["2026/07/01 02:00:00+00", "2026/01/15 02:00:00+00"]})
    out = to_local_time(df)
    assert out["hour"].tolist() == [19, 18]
    assert out["season"].tolist() == ["Summer", "Winter"]

def test_clean_priority():
    out = clean_priority(pd.Series(["Level 0", "Level 1F", "Level", None]))
    assert out.tolist()[:2] == ["P0", "P1"]
    assert pd.isna(out[2]) and pd.isna(out[3])

def test_build_outcome_flags():
    df = pd.DataFrame({"Dispositions": [
        "Primary Case (Case or Cold Theft)",
        "MDT Narrative Only, Mental Health",
        None]})
    out = build_outcome_flags(df)
    assert out["report_created"].tolist()[:2] == [1, 0]
    assert pd.isna(out.loc[2, "report_created"])

def test_select_analysis_sample():
    df = pd.DataFrame({
        "Source": ["Telephone", "OnLine", "911 Call"],
        "Dispositions": ["Incident Report", "Incident Report", None]})
    out = drop_rows(build_outcome_flags(df))
    assert out["Source"].tolist() == ["Telephone"]

def test_group_call_types():
    calls = pd.Series(["CFS 484 - Theft"]*3 + ["CFS 242 - Battery"]*2 + ["CFS 211 - Robbery", None])
    out = group_call_types(calls, n=2)
    assert out.tolist() == ["484 - Theft"] * 3 + ["242 - Battery"] * 2 + ["Other", "Other"]
