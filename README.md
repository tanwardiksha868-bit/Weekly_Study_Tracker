# Weekly Study Time Tracker

A menu-driven Python application to log, analyze, and visualize weekly study sessions using CSV storage, Object-Oriented Programming (`StudySession` class), NumPy, Pandas, Matplotlib, and Seaborn.

## Features
1. **Add a session:** Logs day (`1` = Monday to `7` = Sunday), subject, and positive study minutes into `study_log.csv`.
2. **View saved sessions:** Reads and displays all stored sessions in a clean tabular format.
3. **Show a summary:** Uses **NumPy** for total, average, and longest session statistics, and **Pandas** for grouped totals by subject and day.
4. **Display charts:** Generates and saves a **Bar Chart** (`subject_bar_chart.png`) of total minutes by subject and a **Line Chart** (`daily_line_chart.png`) of total minutes in day order.
5. **Error handling:** Uses `try-except` blocks and input validation to handle invalid inputs and missing CSV files gracefully.

## Setup and Run Instructions
1. Ensure Python 3 is installed on your system.
2. Install the required libraries:
   ```bash
   pip install numpy pandas matplotlib seaborn