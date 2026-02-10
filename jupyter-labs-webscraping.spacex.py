"""
Space X Falcon 9 First Stage Landing Prediction
Web scraping Falcon 9 and Falcon Heavy Launches Records from Wikipedia

Source: https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches
Snapshot date: 9th June 2021
"""

import subprocess
import sys

# Install dependencies if needed
subprocess.check_call([sys.executable, "-m", "pip", "install", "beautifulsoup4", "requests", "-q"])

import requests
from bs4 import BeautifulSoup
import re
import unicodedata
import pandas as pd


# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------

def date_time(table_cells):
    """Return the date and time from an HTML table cell."""
    return [data_time.strip() for data_time in list(table_cells.strings)][0:2]


def booster_version(table_cells):
    """Return the booster version from an HTML table cell."""
    out = ''.join(
        [booster_version for i, booster_version in enumerate(table_cells.strings) if i % 2 == 0][0:-1]
    )
    return out


def landing_status(table_cells):
    """Return the landing status from an HTML table cell."""
    out = [i for i in table_cells.strings][0]
    return out


def get_mass(table_cells):
    """Return the payload mass from an HTML table cell."""
    mass = unicodedata.normalize("NFKD", table_cells.text).strip()
    if mass:
        mass.find("kg")
        new_mass = mass[0:mass.find("kg") + 2]
    else:
        new_mass = 0
    return new_mass


def extract_column_from_header(row):
    """Return a cleaned column name from a table header element."""
    if row.br:
        row.br.extract()
    if row.a:
        row.a.extract()
    if row.sup:
        row.sup.extract()

    colunm_name = ' '.join(row.contents)

    # Filter out digit-only and empty names
    if not colunm_name.strip().isdigit():
        colunm_name = colunm_name.strip()
        return colunm_name


# ---------------------------------------------------------------------------
# TASK 1: Request the Falcon 9 Launch Wiki page
# ---------------------------------------------------------------------------

static_url = (
    "https://en.wikipedia.org/w/index.php"
    "?title=List_of_Falcon_9_and_Falcon_Heavy_launches&oldid=1027686922"
)

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/91.0.4472.124 Safari/537.36"
    )
}

response = requests.get(static_url, headers=headers)

# Parse HTML with BeautifulSoup
soup = BeautifulSoup(response.text, "html.parser")

# Verify the page title
print("Page title:", soup.title)


# ---------------------------------------------------------------------------
# TASK 2: Extract all column/variable names from the HTML table header
# ---------------------------------------------------------------------------

# Find all tables on the page
html_tables = soup.find_all("table")

# The third table (index 2) is the first launch records table
first_launch_table = html_tables[2]

# Extract column names from <th> header elements
column_names = []
th_elements = first_launch_table.find_all("th")

for th in th_elements:
    name = extract_column_from_header(th)
    if name is not None and len(name) > 0:
        column_names.append(name)

print("Column names:", column_names)


# ---------------------------------------------------------------------------
# TASK 3: Create a data frame by parsing the launch HTML tables
# ---------------------------------------------------------------------------

# Initialise the launch dictionary with empty lists
launch_dict = dict.fromkeys(column_names)

# Remove irrelevant column
del launch_dict['Date and time ( )']

launch_dict['Flight No.'] = []
launch_dict['Launch site'] = []
launch_dict['Payload'] = []
launch_dict['Payload mass'] = []
launch_dict['Orbit'] = []
launch_dict['Customer'] = []
launch_dict['Launch outcome'] = []
# Additional columns
launch_dict['Version Booster'] = []
launch_dict['Booster landing'] = []
launch_dict['Date'] = []
launch_dict['Time'] = []

# Parse every wikitable and extract launch records
extracted_row = 0

for table_number, table in enumerate(
    soup.find_all('table', "wikitable plainrowheaders collapsible")
):
    for rows in table.find_all("tr"):
        # Check if the first heading is a flight number (digit)
        if rows.th:
            if rows.th.string:
                flight_number = rows.th.string.strip()
                flag = flight_number.isdigit()
        else:
            flag = False

        row = rows.find_all('td')

        if flag:
            extracted_row += 1

            # Flight Number
            launch_dict['Flight No.'].append(flight_number)

            datatimelist = date_time(row[0])

            # Date
            date = datatimelist[0].strip(',')
            launch_dict['Date'].append(date)

            # Time
            time = datatimelist[1]
            launch_dict['Time'].append(time)

            # Booster version
            bv = booster_version(row[1])
            if not bv:
                bv = row[1].a.string
            print(bv)
            launch_dict['Version Booster'].append(bv)

            # Launch Site
            launch_site = row[2].a.string
            launch_dict['Launch site'].append(launch_site)

            # Payload
            payload = row[3].a.string
            launch_dict['Payload'].append(payload)

            # Payload Mass
            payload_mass = get_mass(row[4])
            launch_dict['Payload mass'].append(payload_mass)

            # Orbit
            orbit = row[5].a.string
            launch_dict['Orbit'].append(orbit)

            # Customer
            customer = row[6].get_text(" ", strip=True)
            launch_dict['Customer'].append(customer)

            # Launch outcome
            launch_outcome = list(row[7].strings)[0]
            launch_dict['Launch outcome'].append(launch_outcome)

            # Booster landing
            booster_landing = landing_status(row[8])
            launch_dict['Booster landing'].append(booster_landing)

# Build the DataFrame
df = pd.DataFrame({key: pd.Series(value) for key, value in launch_dict.items()})

print(df.head())
print(f"\nTotal records extracted: {len(df)}")

# ---------------------------------------------------------------------------
# Export to CSV
# ---------------------------------------------------------------------------

output_file = "jupyter-labs-webscraping.spacex_web_scraped.csv"
df.to_csv(output_file, index=False)
print(f"\nData saved to: {output_file}")
