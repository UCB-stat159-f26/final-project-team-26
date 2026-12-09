import numpy as np
import pandas as pd
import pytest

from stops_collisions_analysis import (
    assign_grid_cell, count_by_cell, filter_berkeley, load_stops, mercator_to_latlon,
)


def test_mercator_to_latlon_known_point():
    lat, lon = mercator_to_latlon([-13611334.7], [4561303.0])
    assert lat[0] == pytest.approx(37.8716, abs=0.001)
    assert lon[0] == pytest.approx(-122.2727, abs=0.001)


def test_mercator_origin_is_zero():
    lat, lon = mercator_to_latlon([0.0], [0.0])
    assert lat[0] == pytest.approx(0.0)
    assert lon[0] == pytest.approx(0.0)


def test_filter_berkeley_drops_bad_coordinates():
    df = pd.DataFrame({"lat": [37.87, 0.0, 38.45, np.nan],
                       "lon": [-122.27, 0.0, -122.70, -122.27]})
    kept = filter_berkeley(df)
    assert len(kept) == 1
    assert kept.loc[0, "lat"] == 37.87


def test_assign_grid_cell_groups_nearby_points():
    cells = assign_grid_cell([37.8700, 37.8701, 37.9000], [-122.2700, -122.2701, -122.2700])
    assert cells[0] == cells[1]
    assert cells[0] != cells[2]


def test_count_by_cell_fills_missing_with_zero():
    stops = pd.DataFrame({"cell": ["a", "a", "b"]})
    collisions = pd.DataFrame({"cell": ["b", "c"]})
    counts = count_by_cell(stops, collisions).set_index("cell")
    assert counts.loc["a", "n_stops"] == 2
    assert counts.loc["a", "n_collisions"] == 0
    assert counts.loc["c", "n_stops"] == 0
    assert counts.loc["c", "n_collisions"] == 1


def test_load_stops_combines_files_and_dedupes(tmp_path):
    old = pd.DataFrame({"LEA_RecordID": ["A1", "A1", "A2"], "PersonNum": [1, 2, 1],
                        "DateTimeOfStop": ["10/01/2020 00:13"] * 3,
                        "TypeOfStop": ["Vehicle", "Vehicle", "Pedestrian"],
                        "Latitude": [37.87] * 3, "Longitude": [-122.27] * 3})
    new = pd.DataFrame({"LEA_Record_ID": ["B1"], "PersonNum": [1],
                        "StopDate": ["01/01/2024"], "StopTime": ["01:20"],
                        "TypeOfStopDesc": ["Vehicular Stop"],
                        "Latitude": [37.86], "Longitude": [-122.26]})
    old.to_csv(tmp_path / "old.csv", index=False)
    new.to_csv(tmp_path / "new.csv", index=False)
    stops = load_stops(tmp_path / "old.csv", tmp_path / "new.csv")
    assert list(stops["stop_id"]) == ["A1", "A2", "B1"]
    assert list(stops["stop_type"]) == ["Vehicle", "Pedestrian", "Vehicle"]
    assert stops["date"].dt.year.tolist() == [2020, 2020, 2024]
