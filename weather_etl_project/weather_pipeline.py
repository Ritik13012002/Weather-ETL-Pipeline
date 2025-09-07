import requests
import pandas as pd
import sqlite3
from datetime import datetime

# --- CONFIGURATION ---
# Replace 'YOUR_API_KEY' with the actual API key you got from OpenWeatherMap
API_KEY = '04bba5f54ba72a698444911f5efabbbf' 
CITIES = ['Kanpur', 'Delhi', 'Mumbai', 'Bangalore', 'Chennai', 'Kolkata']
DB_FILE = 'weather_data.db'
TABLE_NAME = 'weather_log'

def extract_weather_data(api_key, cities):
    """
    Extracts weather data for a list of cities from the OpenWeatherMap API.
    Returns a list of dictionaries, where each dictionary contains the raw weather data for a city.
    """
    print("--- Starting Data Extraction ---")
    raw_data_list = []
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    
    for city in cities:
        # Construct the full API request URL
        params = {
            'q': f'{city},IN', # Added ',IN' for India to be more specific
            'appid': api_key,
            'units': 'metric' # Request temperature in Celsius directly
        }
        
        try:
            response = requests.get(base_url, params=params)
            response.raise_for_status()  # This will raise an error for bad responses (4xx or 5xx)
            raw_data = response.json()
            raw_data_list.append(raw_data)
            print(f"Successfully fetched data for {city}")
        except requests.exceptions.HTTPError as http_err:
            print(f"HTTP error occurred for {city}: {http_err}")
        except Exception as err:
            print(f"An error occurred for {city}: {err}")
            
    print("--- Data Extraction Complete ---\n")
    return raw_data_list

def transform_data(raw_data_list):
    """
    Transforms the raw weather data into a clean Pandas DataFrame.
    Selects relevant fields, renames columns, and adds a timestamp.
    """
    print("--- Starting Data Transformation ---")
    transformed_data = []
    
    for data in raw_data_list:
        # Check if the required keys exist in the API response
        if 'name' in data and 'main' in data and 'weather' in data and 'wind' in data:
            transformed_data.append({
                'city': data['name'],
                'temperature_celsius': data['main']['temp'],
                'humidity_percent': data['main']['humidity'],
                'weather_description': data['weather'][0]['description'],
                'wind_speed_kmh': data['wind']['speed'],
                'record_timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
    
    # Create a Pandas DataFrame
    df = pd.DataFrame(transformed_data)
    print("Data transformed into DataFrame:")
    print(df.head())
    print("\n--- Data Transformation Complete ---\n")
    return df

def load_data_to_db(df, db_file, table_name):
    """
    Loads the transformed DataFrame into a SQLite database table.
    Appends data if the table already exists.
    """
    print("--- Starting Data Loading ---")
    try:
        # Create a connection to the SQLite database
        conn = sqlite3.connect(db_file)
        
        # Use pandas to_sql method to write data to the table
        # 'if_exists='append'' will add the new data without deleting existing data
        df.to_sql(table_name, conn, if_exists='append', index=False)
        
        print(f"Data successfully loaded into '{table_name}' table in '{db_file}'")
        
        # Close the connection
        conn.close()
        
    except sqlite3.Error as e:
        print(f"Database error: {e}")
    except Exception as e:
        print(f"An error occurred during data loading: {e}")
        
    print("--- Data Loading Complete ---")


# --- MAIN EXECUTION ---
if __name__ == "__main__":
    print("====== Weather ETL Pipeline Started ======\n")
    
    # Step 1: Extract
    raw_weather_data = extract_weather_data(API_KEY, CITIES)
    
    # Proceed only if we have some data
    if raw_weather_data:
        # Step 2: Transform
        transformed_df = transform_data(raw_weather_data)
        
        # Proceed only if the DataFrame is not empty
        if not transformed_df.empty:
            # Step 3: Load
            load_data_to_db(transformed_df, DB_FILE, TABLE_NAME)
            
    print("\n====== Weather ETL Pipeline Finished ======")
