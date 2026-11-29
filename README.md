# 🏅 Olympic-Historica
### Exploring Olympic History Through Data Analytics

Olympic-Historica is an interactive data analytics dashboard built using Python and Streamlit. It explores historical Olympic Games data to uncover insights about medal tallies, participating nations, sporting events, and athlete performances.

The project transforms historical Olympic datasets into interactive visualizations and analytical insights.


## 📸 Dashboard Preview

### Medal Tally
![Olympic Medal Tally](screenshots/01-medal-tally.png)

### Overall Olympic Analysis
![Overall Analysis](screenshots/02-overall-analysis.png)

### Country-Wise Analysis
![Country Analysis](screenshots/03-country-analysis.png)

### Athlete-Wise Analysis
![Athlete Analysis](screenshots/04-athlete-analysis.png)


## 🚀 Features

### 1. Medal Tally
- View overall Olympic medal standings.
- Filter medal statistics by country and Olympic year.
- Compare Gold, Silver, Bronze and total medals.

### 2. Overall Olympic Analysis
- Total Olympic editions, host cities and sports.
- Number of events, participating nations and athletes.
- Growth of participating nations over time.
- Trends in Olympic events and athlete participation.
- Heatmap of sporting events across Olympic editions.
- Most successful athletes.

### 3. Country-Wise Analysis
- Explore a country's historical medal performance.
- Track medal counts across Olympic editions.
- Analyze country-wise sporting strengths.
- Identify the most successful athletes representing a country.

### 4. Athlete-Wise Analysis
- Analyze athlete age distributions.
- Compare age distributions across medal categories.
- Explore athlete performance across different sports.
- Analyze height versus weight patterns.
- Compare male and female participation over time.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Interactive dashboard |
| Pandas | Data manipulation |
| Plotly | Interactive visualizations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |

## 📂 Project Structure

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

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/anujrajput1503/Olympic-Historica.git
```

### 2. Navigate to the project directory

```bash
cd Olympic-Historica
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows:**

```powershell
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## 📊 Dataset

The project uses two CSV files:

- `athlete_events.csv` – Olympic athlete participation and event records.
- `noc_regions.csv` – National Olympic Committee codes and corresponding regions.

The preprocessing module filters Summer Olympic records, merges region information, handles missing medal values and prepares the dataset for analysis.

## 🧠 Key Learning Outcomes

- Data cleaning and preprocessing using Pandas.
- Exploratory Data Analysis (EDA).
- Working with historical datasets.
- Interactive dashboard development using Streamlit.
- Data visualization using Plotly, Matplotlib and Seaborn.
- Modular Python programming.

## 🔮 Future Improvements

- Add Winter Olympic Games analysis.
- Improve dashboard UI and user experience.
- Add advanced statistical insights.
- Introduce additional interactive filters.
- Deploy the application publicly.

## 👨‍💻 Author

**Anuj Rajput**

GitHub: [@anujrajput1503](https://github.com/anujrajput1503)

---

⭐ If you find this project interesting, consider giving it a star!

**Olympic-Historica — Exploring the history of the Olympic Games through data.**