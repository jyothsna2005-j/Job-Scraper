# Job Scraper Pipeline

A robust, modular Python pipeline that collects job postings, cleans the data using `pandas`, and visualizes hiring trends using `matplotlib` and `seaborn`.

**Author**: @jyothsna

## Architecture
The application runs through three distinct modules:
1. `scraper.py`: Fetches job data out of `realpython.github.io/fake-jobs`.
2. `cleaner.py`: Loads the raw data, cleans up whitespaces/duplicates, and emits `cleaned_jobs.csv`.
3. `visualizer.py`: Reads the dataframe and exports PNG charts depicting the top location and company hiring trends.

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone https://github.com/jyothsna/job-scraper.git
   cd job-scraper
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On Unix or MacOS
   source venv/bin/activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Simply run the main orchestrator script:
```bash
python main.py
```

Check the generated `cleaned_jobs.csv` and the `*.png` visualizations!
