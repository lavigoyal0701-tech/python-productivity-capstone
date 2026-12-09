# Integrated Python Task & Productivity Management System

## Overview
A modular command-line Python application that allows users to manage daily tasks, persist records in CSV format, analyze productivity metrics using Pandas, and generate visual insights using Matplotlib.

## Project Structure
- `main.py` — Main menu interface and centralized exception handling.
- `task_manager.py` — CRUD operations (Add, Display, Update, Search, Delete) and CSV file persistence.
- `analytics.py` — Pandas data aggregation and Matplotlib chart generation.
- `tasks.csv` — Persistent task dataset with sample records.
- `charts/` — Output directory containing generated PNG visualizations.

## Prerequisites
Install required third-party libraries:
```bash
pip install pandas matplotlib