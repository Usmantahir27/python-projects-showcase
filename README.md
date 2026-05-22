# Python Assignments Portfolio

This repository is a polished portfolio of university Python assignments designed for recruiters and interview review.

## Portfolio overview

Each assignment is organized as a standalone project with its own README and dependency list.

- `assignments/data-analysis` — sample exploratory data analysis with pandas and matplotlib.
- `assignments/data-analysis/ehu-projects` — imported EHU Practical Data Analysis coursework.
- `assignments/web-scraper` — web scraping using requests and BeautifulSoup.
- `assignments/ml-project` — a machine learning classification example using scikit-learn.
- `assignments/real-assignments` — actual university assignment notebooks.

## Tech stack

- Python 3.11+
- pandas
- matplotlib
- requests
- beautifulsoup4
- scikit-learn

## Setup

```bash
cd python-assignments-portfolio
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run examples

```bash
python assignments/data-analysis/main.py
python assignments/web-scraper/scraper.py
python assignments/ml-project/model.py
```

## Project improvements

- Replace the sample scripts with actual assignment code.
- Add notebooks, data files, reports, and screenshots for each project.
- Keep README summaries and project comments clear for recruiters.

## CI

A GitHub Actions workflow is included at `.github/workflows/python-app.yml` to verify the sample projects run on push.

## Notes for recruiters

This repository is structured to demonstrate:

- clean project organization
- readable Python code
- dependency management
- reproducible execution
