# Patterns in Berkeley Policing: Traffic Safety, Crime, Use of Force, and Calls for Service
*Stat 159 Final Project - Team 26*

[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/UCB-stat159-f26/final-project-team-26/HEAD)

Our [project website](https://ucb-stat159-f26.github.io/final-project-team-26/) provides an overview of our research, individual analyses, main report, and team contributions. The website was developed using Quarto and is hosted through GitHub Pages. Visitors can also launch Binder directly from the website to reproduce our analyses in an interactive Jupyter environment.

## Overview
This project uses datasets from the [Berkeley Police Transparency Hub](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/search) to ask four questions about how policing in Berkeley shows up in the data. Each team member investigated one question, and the [`main.ipynb`](main.ipynb) report brings the results together.

| Question | Data | Date Downloaded | Owner |
|---|---|---|---|
| Is there a relationship between having a high number of traffic stops and high collision rates in an area? | [Stop Data](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/datasets/3c9b2272178549698b3fde550ca33ba9/about) & [Collision Data](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/datasets/fcb1720b81844fed9d2212ffe2f35c74/about) | 12/07/2026 | Zacharia |
| How have violent and nonviolent crime trends in Berkeley changed between 2016 and 2025, and do their rates of change differ significantly? | [Crime Cases Data](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/datasets/4f77ec668f354c24aeabc101cfc23e35/explore) | 12/10/2026 | Mireya |
| How do the frequency and severity of reported police use of force differ across racial groups in Berkeley, and how have these patterns changed over time? | [Use of Force](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/datasets/589c81d7e33f49748525c9c9df751ab7/about) | 12/08/2026 | Kandra |
| Which call characteristics are associated with a police report being written, and how well can they predict it? | [Calls for Service](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/datasets/3be134af40954e19a3d308779a65f175/about) | 12/07/2026 | Lily |

The raw datasets for each of these analyses can be found in [`data/raw/`](data/raw/) and the cleaned datasets can be found in [`data/processed/`](data/processed/).

## Motivation

Understanding patterns in police activity is important for evaluating public safety, policing practices, and the allocation of public resources. Using publicly available data from the Berkeley Police Department's Transparency Hub, our project investigates the relationship between traffic stops and collisions, changes in violent and nonviolent crime, racial differences in reported use of force, and the characteristics of calls that result in police reports. Together, these analyses aim to provide a better understanding of policing patterns and public safety in Berkeley through data-driven research.

## Repository Structure

```
final-project-team-26/
├── README.md                      # Project overview, setup, and how to run the analysis
├── instructions.md                # The course's final project instructions
├── environment.yml                # Conda environment with all dependencies
├── pyproject.toml                 # Installs the modules in src/ so notebooks can import them
├── Makefile                       # Automated environment setup, analysis, and testing
├── LICENSE                        # Project licensing conditions
├── ai-documentation.txt           # Documentation of AI usage
├── .gitignore                     # Files git should not track (caches, generated website files)
│
├── main.ipynb                     # Main report: summarizes and discusses all four analyses
├── contributions.ipynb            # Author contributions and personal reflections
│
├── _quarto.yml                    # Website configuration (navigation, theme, page list)
├── index.qmd                      # Website homepage
├── styles.css                     # Website styling (colors, cards, navigation)
├── _freeze/                       # Saved Quarto outputs so the website rebuilds consistently
│   ├── index/
│   │   └── execute-results/       # Saved results from rendering the homepage
│   └── site_libs/
│       └── clipboard/             # Quarto's copy-to-clipboard code for the code blocks
│
├── notebooks/                     # Analysis notebooks, one section per research question
│   ├── 01_traffic_safety_cleaning.ipynb   # Cleans stop and collision data
│   ├── 01_traffic_safety_analysis.ipynb   # Stops vs. collisions analysis
│   ├── 02_crime_trend_analysis.ipynb      # Crime trends analysis
│   ├── 03_use_of_force.ipynb              # Use of force by race analysis
│   └── 04_calls_for_service.ipynb         # Calls outcome analysis
│
├── src/                           # Functions imported by the notebooks
│   ├── calls_outcome_analysis.py          # Calls for service functions
│   ├── crime_trend_analysis.py            # Crime functions
│   ├── force_race_analysis.py             # Use of force functions
│   └── stops_collisions_analysis.py       # Stops and collisions functions
│
├── tests/                         # Tests for the functions in src/
│   ├── test_calls_outcome_analysis.py
│   ├── test_crime_trend_analysis.py
│   ├── test_force_race_analysis.py
│   └── test_stops_collisions_analysis.py
│
├── data/
│   ├── raw/                       # Original files downloaded from the Berkeley Police Transparency Hub
│   │   ├── calls_for_service/
│   │   ├── crime_cases/
│   │   ├── stop_data/
│   │   ├── traffic_safety/
│   │   └── use_of_force/
│   └── processed/                 # Cleaned datasets saved by the analysis notebooks
│       ├── calls_for_service/
│       ├── crime_cases/
│       ├── traffic_safety/
│       └── use_of_force/
│
└── outputs/                       # Figures and tables saved by the analysis notebooks
    ├── calls_for_service/
    ├── traffic_safety/
    ├── crime_cases/
    └── use_of_force/
```

## Setup
1. Clone the repository: `git clone https://github.com/UCB-stat159-f26/final-project-team-26.git`, then move into it with `cd final-project-team-26`.
2. From the repository root, create the environment with `conda env create -f environment.yml`, then activate it with `conda activate bpd-analysis`.
3. The environment also installs the modules in `src/` (through `pyproject.toml`), so the notebooks can import them. 

## Data

The raw data comes from the [Berkeley Police Transparency Hub](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/search). The raw files are in [`data/raw/`](data/raw/), and the cleaned versions saved by the notebooks are in [`data/processed/`](data/processed/).

### Data Sources

- [Stop Data](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/stop-data)
- [Traffic Safety Data](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/traffic-safety)
- [Crime Data](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/crimes)
- [Use of Force Data](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/use-of-force)
- [Calls for Service Data](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/cfs-stats)

**Note:** The Transparency Hub updates its datasets over time, so a new download may have more rows than the ones used here. Refer to the `Date Downloaded` column in the `Overview` section for the dates these datasets were downloaded.

## Running the Analysis

You can run the notebooks by hand from the [`notebooks/`](notebooks/) folder. Run each analysis notebook in order:

1. [`01_traffic_safety_cleaning.ipynb`](notebooks/01_traffic_safety_cleaning.ipynb)
2. [`01_traffic_safety_analysis.ipynb`](notebooks/01_traffic_safety_analysis.ipynb)
3. [`02_crime_trend_analysis.ipynb`](notebooks/02_crime_trend_analysis.ipynb)
4. [`03_use_of_force.ipynb`](notebooks/03_use_of_force.ipynb)
5. [`04_calls_for_service.ipynb`](notebooks/04_calls_for_service.ipynb)

Then, run the [`main.ipynb`](main.ipynb) report, which reads the figures and data that the analysis notebooks save.

## Makefile Instructions

The Makefile automates the execution of the analysis notebooks, installation of project modules, and unit testing.

To create or update the Conda environment on Berkeley DataHub, run:

```bash
make env
conda activate bpd-analysis
```

Once the environment is active, the following commands can be executed from the repository root:

| Command | Description |
|---|---|
| `make setup` | Installs the project Python modules |
| `make all`   | Executes all seven project notebooks, including the analysis notebooks, main report, and author contributions |
| `make test`  | Runs all project unit tests |
| `make help`  | Displays available Makefile commands |

Both `make all` and `make test` automatically install the project modules before execution.

## Testing
To run all project unit tests, execute the following command from the repository root with the `bpd-analysis` environment active:

```bash
make test
```

Alternatively, tests can be run directly using `pytest`.

## Results
- **Traffic safety analysis:** Areas with more police stops also had more traffic collisions (Spearman correlation of 0.84, with a 95% confidence interval of 0.78 to 0.88). The relationship held for vehicle (0.80), pedestrian (0.85), and bicycle stops (0.65, though there were only 469 bicycle stops), for injury collisions only (0.84), and in each full year from 2021 to 2025 (0.70 to 0.80).
- **Crime trend analysis:** Between 2016 and 2025, recorded nonviolent crime decreased by approximately 17.66%, while violent crime increased by 0.15%. Both crime classifications reached their highest annual counts in 2023 before their trends began to diverge. The log-linear regression model estimated an annual increase of 0.64% for violent crime and an annual decline of 0.86% for nonviolent crime. However, the difference in estimated growth trends was not statistically significant at the 5% significance level (p-value = 0.3564).
- **Use of force analysis:** Black subjects made up the largest share of reported use of force (45.57% of 2,199 unique subject-incident records), followed by White (28.51%) and Hispanic (15.46%) subjects, and they had the most records in every year from 2021 to 2025. Level 1 was the most common force level across groups, and Level 4 was extremely rare.
- **Calls for service analysis:** Call type is by far the strongest predictor of whether a police report is written (test AUC is 0.859 alone). Burglary, stolen vehicle, and grand theft calls had report rates of 80-84%, while parking violation and wireless 911 calls were under 1%. Adding source, progress, and priority as predictors raises the AUC only slightly (0.869), while time and location add almost nothing.

## Website

The project website was developed using Quarto and includes
the main report, individual analysis notebooks, and author
contributions and reflections.

With Quarto installed, the website can be rendered locally
by running the following command from the repository root:

```bash
quarto render
```

Rendering the website creates a local `_site/` folder, which is not tracked by git.
The website is published using GitHub Pages.
  
## License
This project follows the Reproducible Research Standard: code is under the BSD 3-Clause License, text and figures are under CC BY 4.0, and our processed data is under CC0. The raw BPD data is not covered. See [LICENSE](LICENSE) for details.

## Team
**Authors:** Zacharia Makari, Mireya Abeywardane, Kandra Chau, and Lily Ridley

Individual team member contributions, challenges, lessons learned, and reflections are documented in our [Contributions and Reflections Notebook](contributions.ipynb).
