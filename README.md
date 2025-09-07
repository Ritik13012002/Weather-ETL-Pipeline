# Real-Time Weather Data ETL Pipeline

## Project Overview

This project is a simple, functional ETL (Extract, Transform, Load) pipeline created using Python. It's designed to fetch real-time weather data for several major Indian cities from the OpenWeatherMap API, clean and structure the data, and then load it into a SQLite database for storage and future analysis.

This project was built to demonstrate core data engineering skills.

## Technologies Used

* **Language:** Python
* **Libraries:**
    * **Pandas:** For data manipulation and transformation.
    * **Requests:** For making API calls to fetch data.
* **Database:** SQLite3

## ETL Process

1.  **Extract:** The pipeline connects to the OpenWeatherMap API and fetches the current weather data for a predefined list of cities.
2.  **Transform:** The raw JSON data from the API is parsed and cleaned using Pandas. Key information (like temperature, humidity, and wind speed) is selected, and a timestamp is added.
3.  **Load:** The final, clean data is loaded into a local SQLite database table named `weather_log`. The pipeline is designed to append new data with each run, creating a historical record.

## How to Run

1.  Clone the repository.
2.  Install the required libraries: `pip install pandas requests`
3.  Replace `'YOUR_API_KEY'` in the `weather_pipeline.py` script with your own key from OpenWeatherMap.
4.  Run the script: `python weather_pipeline.py`
