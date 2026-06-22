# Smart Study Planner Agent

## Overview

Smart Study Planner Agent is a simple AI-powered application that helps students create a personalized daily study schedule based on subjects, exam deadlines, and available study hours.

The project demonstrates a multi-agent architecture using three logical agents:

* **Planner Agent** – Prioritizes subjects based on exam dates.
* **Scheduler Agent** – Allocates study hours and generates a timetable.
* **Reviewer Agent** – Reviews the schedule and suggests improvements.

## Features

* Prioritize subjects with nearer deadlines.
* Generate a daily study plan.
* Recommend revision sessions.
* Include break reminders.
* Simple Streamlit web interface.

## Project Structure

```
smart-study-planner/
│── app.py
│── planner.py
│── scheduler.py
│── reviewer.py
│── requirements.txt
└── README.md
```

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
streamlit run app.py
```

## Example Input

Subjects:

* DBMS, 2 days left
* DSA, 5 days left
* OS, 8 days left

Available study hours:

```
6
```

## Example Output

```
09:00 - 11:00  DBMS
11:15 - 01:15  DSA
02:00 - 03:00  OS
03:15 - 04:00  Revision
```

## Multi-Agent Workflow

```
User
   │
   ▼
Planner Agent
   │
   ▼
Scheduler Agent
   │
   ▼
Reviewer Agent
   │
   ▼
Final Study Plan
```
