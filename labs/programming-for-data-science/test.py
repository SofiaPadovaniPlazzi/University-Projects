import pandas as pd
import requests
from io import StringIO

# URL of the dataset
url = "https://www.kaggle.com/datasets/imdevskp/corona-virus-report?select=covid_19_clean_complete.csv#:~:text=calendar_view_week-,covid_19_clean_complete,-.csv"

# Send a GET request to the URL
response = requests.get(url)

# Check if the request was successful
if response.status_code == 200:
    # Read the content of the response into a pandas DataFrame
    df = pd.read_csv(StringIO(response.text))
    # Display the first few rows of the DataFrame
    print(df.head())
else:
    # If the request was not successful, print an error message
    print(f"Failed to fetch data. Status code: {response.status_code}")

