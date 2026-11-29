# Olympic-Historica

### Exploring Olympic History Through Data Analytics

Olympic-Historica is an interactive dashboard built with Python and Streamlit to explore historical Summer Olympic Games data. It brings athlete and event records together to help users explore medal standings, participation trends, country performance, and athlete statistics.

**Live Demo:** [Open Olympic-Historica](https://olympic-historica-gfhbpbr8ln8ngrvopedyth.streamlit.app/)

**Source Code:** [GitHub Repository](https://github.com/anujrajput1503/Olympic-Historica)

## Dashboard Preview

### Medal Tally
![Olympic Medal Tally](screenshots/01-medal-tally.png)

### Overall Olympic Analysis
![Overall Analysis](screenshots/02-overall-analysis.png)

### Country-Wise Analysis
![Country Analysis](screenshots/03-country-analysis.png)

### Athlete-Wise Analysis
![Athlete Analysis](screenshots/04-athlete-analysis.png)

## Features

### 1. Medal Tally
- View overall Olympic medal standings.
- Filter medal statistics by country and Olympic year.
- Compare Gold, Silver, Bronze, and total medals.

### 2. Overall Olympic Analysis
- View the number of Olympic editions, host cities, sports, events, nations, and athletes.
- Explore participation trends for nations and athletes over time.
- Track the number of events across Olympic editions using a heatmap.
- View the most successful athletes.

### 3. Country-Wise Analysis
- Explore a country's medal tally across Olympic editions.
- View country-wise strengths across different sports.
- Find the most successful athletes representing a country.
- Handle countries with no medal records without breaking the dashboard.

### 4. Athlete-Wise Analysis
- Explore age distributions for athletes and medal winners.
- Compare gold medalist age distributions across selected sports.
- Analyze height and weight by sport, medal, and sex.
- Compare male and female participation over the years.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Interactive web dashboard |
| Pandas | Data cleaning and manipulation |
| Plotly | Interactive charts |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |

## Project Structure

```text
Olympic-Historica/
│
├── app.py
├── helper.py
├── preprocessor.py
│
├── athlete_events.csv
├── noc_regions.csv
│
├── requirements.txt
├── setup.sh
├── procfile
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/anujrajput1503/Olympic-Historica.git
```

### 2. Navigate to the project directory

```bash
cd Olympic-Historica
```

### 3. Create and activate a virtual environment

**Windows:**

```powershell
python -m venv .venv
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## Dataset

The project uses two CSV files:

- `athlete_events.csv` – Olympic athlete participation and event records.
- `noc_regions.csv` – National Olympic Committee codes and corresponding regions.

The preprocessing module filters the data to Summer Olympics, joins the region information, removes duplicate records, and prepares medal columns for analysis.

## What I Practiced

- Data cleaning and preprocessing using Pandas.
- Exploratory Data Analysis (EDA) on historical data.
- Building interactive dashboards with Streamlit.
- Creating visualizations with Plotly, Matplotlib, and Seaborn.
- Organizing application logic into separate Python modules.
- Deploying a Streamlit application.

## Future Improvements

- Add Winter Olympic Games analysis.
- Add more filters and comparisons.
- Explore additional statistical insights and athlete records.
- Further improve dashboard usability and visual design.

## Author

**Anuj Rajput**

GitHub: [@anujrajput1503](https://github.com/anujrajput1503)

---

**Olympic-Historica — Exploring Olympic history through data.**
