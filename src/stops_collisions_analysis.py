"""Functions for comparing BPD stops and traffic collisions in Berkeley."""

import numpy as np
import pandas as pd


def load_stops(path_2020_2023, path_2024_present):
    """Load both stop data files and combine them into one table.

    The two files use different column names, and they have one row per
    person stopped, so duplicate stop IDs are dropped to get one row per stop.

    Parameters
    ----------
    path_2020_2023 : str
        Path to the 2020-2023 stop data CSV.
    path_2024_present : str
        Path to the 2024-present stop data CSV.

    Returns
    -------
    pandas.DataFrame
        Columns stop_id, date, stop_type, lat, lon.
    """
    old = pd.read_csv(path_2020_2023, low_memory=False)
    old = old.rename(columns={"LEA_RecordID": "stop_id", "TypeOfStop": "stop_type",
                              "Latitude": "lat", "Longitude": "lon"})
    old["date"] = pd.to_datetime(old["DateTimeOfStop"], format="%m/%d/%Y %H:%M")

    new = pd.read_csv(path_2024_present, low_memory=False)
    new = new.rename(columns={"LEA_Record_ID": "stop_id", "Latitude": "lat",
                              "Longitude": "lon"})
    new["date"] = pd.to_datetime(new["StopDate"], format="%m/%d/%Y")
    new["stop_type"] = new["TypeOfStopDesc"].replace({"Vehicular Stop": "Vehicle",
                                                      "Pedestrian Stop": "Pedestrian",
                                                      "Bicycle Stop": "Bicycle"})

    columns = ["stop_id", "date", "stop_type", "lat", "lon"]
    stops = pd.concat([old[columns], new[columns]])
    stops = stops.drop_duplicates("stop_id")
    return stops.reset_index(drop=True)


def mercator_to_latlon(x, y):
    """Convert Web Mercator x/y coordinates (in meters) to latitude and longitude.

    The collision data uses Web Mercator coordinates, but the stop data uses
    latitude and longitude, so we convert the collisions to match.

    Parameters
    ----------
    x, y : list or array of float
        Web Mercator coordinates in meters.

    Returns
    -------
    lat, lon : numpy arrays
        Latitude and longitude in degrees.
    """
    radius = 6378137
    x = np.array(x)
    y = np.array(y)
    lon = np.degrees(x / radius)
    lat = np.degrees(2 * np.arctan(np.exp(y / radius)) - np.pi / 2)
    return lat, lon


def filter_berkeley(df):
    """Keep only the rows with a location inside Berkeley.

    This removes missing locations, placeholder (0, 0) locations, and points
    that were placed far outside the city.

    Parameters
    ----------
    df : pandas.DataFrame
        Table with 'lat' and 'lon' columns.

    Returns
    -------
    pandas.DataFrame
        Only the rows inside Berkeley.
    """
    in_lat = (df["lat"] >= 37.84) & (df["lat"] <= 37.91)
    in_lon = (df["lon"] >= -122.33) & (df["lon"] <= -122.23)
    return df[in_lat & in_lon].reset_index(drop=True)


def assign_grid_cell(lat, lon, cell_size_m=500):
    """Label each point with the grid square it falls in.

    The city is split into squares about cell_size_m meters on each side.

    Parameters
    ----------
    lat, lon : list or array of float
        Latitude and longitude in degrees.
    cell_size_m : float
        Side length of each square in meters.

    Returns
    -------
    list of str
        A label like "84305_-96547" for each point. Points in the same
        square get the same label.
    """
    meters_per_degree_lat = 111320
    meters_per_degree_lon = 111320 * np.cos(np.radians(37.87))
    rows = np.floor(np.array(lat) * meters_per_degree_lat / cell_size_m).astype(int)
    cols = np.floor(np.array(lon) * meters_per_degree_lon / cell_size_m).astype(int)
    return [f"{r}_{c}" for r, c in zip(rows, cols)]


def count_by_cell(stops, collisions):
    """Count the stops and collisions in each grid square.

    Parameters
    ----------
    stops, collisions : pandas.DataFrame
        Tables with a 'cell' column from assign_grid_cell().

    Returns
    -------
    pandas.DataFrame
        Columns cell, n_stops, n_collisions. A square with no stops or no
        collisions gets a count of 0.
    """
    counts = pd.DataFrame({"n_stops": stops["cell"].value_counts(),
                           "n_collisions": collisions["cell"].value_counts()})
    counts = counts.fillna(0).astype(int)
    counts.index.name = "cell"
    return counts.reset_index()
