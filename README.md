# Patterns in Berkeley Policing: Traffic Stops, Crime, Use of Force, and Calls for Service
*Stat 159 Final Project - Team 26*

[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/UCB-stat159-f26/final-project-team-26/HEAD)

Website: TODO

## Overview
This project uses datasets from the [Berkeley Police Transparency Hub](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/search) to ask four questions about how policing in Berkeley shows up in the data. Each team member investigated one question, and the [`main.ipynb`](main.ipynb) report brings the results together.

| Question | Data | Date Downloaded | Owner |
|---|---|---|---|
| Is there a relationship between having a high amount of stops and high collision rates in an area? | [Stop Data](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/datasets/3c9b2272178549698b3fde550ca33ba9/about) & [Collision Data](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/datasets/fcb1720b81844fed9d2212ffe2f35c74/about) | FILL IN | Zacharia |
| Are recorded arrest counts increasing over time for both males and females, and are their rates of growth significantly different? | [Crime Data (Arrests)](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/datasets/1c7ee9682ff84bf08bc833e43ab6286b/about) | FILL IN | Mireya |
| How do the frequency and severity of reported police use of force differ across racial groups in Berkeley, and how have these patterns changed over time? | [Use of Force](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/datasets/589c81d7e33f49748525c9c9df751ab7/about) | FILL IN | Kandra |
| Which call characteristics are associated with a police report being written, and how well can they predict it? | [Calls for Service](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/datasets/3be134af40954e19a3d308779a65f175/about) | 12/07/2026 | Lily |

The raw datasets for each of these analyses can be found in [`data/raw/`](data/raw/) and the cleaned datasets can be found in [`data/processed/`](data/processed/).

## Repository Structure

```
final-project-team-26/
├── README.md                      # Project overview, setup, and how to run the analysis
├── instructions.md                # The course's final project instructions
├── environment.yml                # Conda environment with all dependencies
├── pyproject.toml                 # Installs the modules in `src/` so notebooks can import them
├── .gitignore                     # Files git should not track (caches, generated website files)
│
├── main.ipynb                     # Main report: summarizes and discusses all four analyses
├── contributions.ipynb            # Author contributions and personal reflections
│
├── website/                       # Everything used to build the Quarto website
│   ├── _quarto.yml                # Website settings (navigation, theme)
│   ├── index.qmd                  # Website homepage
│   ├── styles.css                 # Custom website styling (navigation and heading colors)
│   └── _freeze/                   # Saved notebook results so the website builds without re-running code
│       ├── index/execute-results/
│       └── site_libs/
│
├── notebooks/                     # Analysis notebooks, one section per research question
│   ├── 01_traffic_safety_cleaning.ipynb   # Cleans stop and collision data
│   ├── 01_traffic_safety_analysis.ipynb   # Stops vs. collisions analysis
│   ├── 02_crime.ipynb                     # Crime trends analysis
│   ├── 03_use_of_force.ipynb              # Use of force by race analysis
│   └── 04_calls_for_service.ipynb         # Call outcomes analysis 
│
├── src/                           # Functions imported by the notebooks
│   ├── calls_outcome_analysis.py          # Calls for service functions
│   ├── force_race_analysis.py             # Use of force functions
│   └── stops_collisions_analysis.py       # Stops and collisions functions
│
├── tests/                         # Tests for the functions in src/
│   ├── test_calls_outcome_analysis.py
│   ├── test_force_race_analysis.py
│   └── test_stops_collisions_analysis.py
│
├── data/
│   ├── raw/                       # Original files downloaded from the Berkeley Police Transparency Hub
│   └── processed/                 # Cleaned datasets saved by the analysis notebooks
│       ├── calls_for_service/
│       ├── traffic_safety/
│       └── use_of_force/
│
└── outputs/                       # Figures and tables saved by the analysis notebooks
    ├── calls_for_service/
    ├── traffic_safety/
    └── use_of_force/
```
    
## Setup
1. Clone the repository: `git clone https://github.com/UCB-stat159-f26/final-project-team-26.git`, then move into the folder.
2. Create the environment with `conda env create -f environment.yml`, then activate it with `conda activate bpd-analysis`.
3. The environment also installs the modules in `src/` (through `pyproject.toml`), so the notebooks can import them.

## Data
The raw data comes from the [Berkeley Police Transparency Hub](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/search). The raw files are in [`data/raw/`](data/raw/), and the cleaned versions saved by the notebooks are in [`data/processed/`](data/processsed/). 

**Note:** the Transparency Hub updates its datasets over time, so a new download may have more rows than the ones used here.

## Running the Analysis

## Testing

## Results

## License
TODO

## Team
**Authors:** Zacharia Makari, Mireya Abeywardane, Kandra Chau, and Lily Ridley\
See [`contributions.ipynb`](contributions.ipynb) for who did what.
