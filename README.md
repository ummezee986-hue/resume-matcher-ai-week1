# Resume Matcher AI

Week 1 Task 1: AI Resume Matcher with Reproducible Synthetic Dataset Generation.

## Project Overview

This project generates synthetic data for an AI-powered resume matching system.

The dataset generator uses a fixed random seed to ensure reproducible results.

## Dataset Details

The generator produces:

- 300 synthetic candidates
- 60 job postings
- 1,200 application outcomes

The dataset includes:
- Different cities and experience levels.
- Fresh graduates and experienced candidates.
- Mixed-case skills and skill aliases.
- Application timestamps spanning six months.
- Shortlisted outcomes represented by 0 or 1.

## Generated Files

Three CSV files are saved inside `data/synthetic/`:

- `candidates.csv`
- `jobs.csv`
- `applications.csv`

## Setup Instructions

### Step 1: Clone the Repository

```bash
git clone https://github.com/ummezee986-hue/resume-matcher-ai-week1.git
cd resume-matcher-ai-week1
```

### Step 2: Install Dependencies

Create a virtual environment:

```bash
python -m venv .venv
```

Activate on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```


### Step 3: Generate Dataset and Run Tests

Generate the synthetic dataset:

```bash
python src/matcher/data_gen.py
```

Run the tests:

```bash
python -m pytest -q
```

## Reproducibility

The generator uses a fixed default seed of 42.

Repeated runs with the same seed produce identical CSV outputs.

The test suite checks dataset counts and byte-identical output files.

## Project Structure

```text
resume-matcher-ai-week1/
├── src/
│   └── matcher/
│       ├── __init__.py
│       ├── data_gen.py
│       ├── taxonomy/
│       │   └── __init__.py
│       ├── ranking/
│       │   └── __init__.py
│       ├── safety/
│       │   └── __init__.py
│       └── api/
│           └── __init__.py
├── tests/
│   └── test_data_gen.py
├── data/
│   └── synthetic/
│       └── .gitkeep
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```
