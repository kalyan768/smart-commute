# Smart Commute & Crowd Predictor

A real-time transport analytics dashboard that estimates bus-stop crowd levels using GTFS public transit data and visualizes commuter demand trends.

This project demonstrates how transit schedule data can be used to build a smart commuting assistance system.

---

## Project Overview

Smart Commute analyzes GTFS transport data to estimate crowd levels at bus stops and display crowd trends across the day.  
The dashboard helps commuters identify busy stops and plan faster journeys.

The system uses trip frequency from transit schedules as a proxy for crowd intensity.

---

## Features

- GTFS dataset integration
- Stop-level crowd estimation
- Flask REST API backend
- Interactive dashboard UI
- Chart.js crowd trend visualization
- Real transit stop data

---

## Tech Stack

- Python
- Pandas
- Flask
- Chart.js
- HTML/CSS
- GTFS (General Transit Feed Specification)

---

## Project Structure

smart-commute/
│
├── backend/
│ └── api.py
│
├── frontend/
│ └── index.html
│
├── data/
│ ├── gtfs/
│ └── gtfs_stop_crowd.csv
│
├── gtfs_crowd_builder.py
├── requirements.txt
└── README.md

---

## How It Works

1. GTFS stop_times data is processed
2. Trip frequency per stop is calculated
3. Stops are classified into crowd levels
4. Flask API serves crowd data
5. Dashboard visualizes predictions and trends

---

## Installation

Clone the repository:

git clone https://github.com/YOUR_USERNAME/smart-commute.git

cd smart-commute


Install dependencies:
pip install -r requirements.txt


---

## Run the Project

Build GTFS crowd dataset:

python gtfs_crowd_builder.py


Start backend server:
cd backend
python api.py

Open dashboard:

frontend/index.html

---

## Future Improvements

- Real-time passenger data integration
- Route-level crowd prediction
- Peak-hour detection
- Map visualization
- Deployment to cloud
- Machine learning forecasting model

---

## Author

Mandadhi Kalyan  
Smart Commute & Crowd Predictor Project  
B.Tech Student | Software Developer  
GitHub: https://github.com/kalyan768


