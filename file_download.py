import requests
import os
import pdfplumber
import re
import pandas as pd

'''This script downloads Las Vegas Gaming data from the official web yo be used for a data science project'''

# This is the URL for the Jan 2026
# I have to automate the way this URLs are passed by to void going to look for it
# Here I defiined my constants

PDF_URL = "https://www.gaming.nv.gov/siteassets/content/about/abb-revenue/2026jan-abrrevenue.pdf"
LOCAL_FILE = "jan_2026_report.pdf"

def download_vegas_report():

    # Send a request to the url
    try:
        print(f"Connecting to Nevada Gaming Control Board...")
        response = requests.get(PDF_URL, timeout=10)

        response.raise_for_status()

        with open(LOCAL_FILE, 'wb') as f:
            f.write(response.content)
        print("Download complete.")

    except request.exceptions.RequestException as e:
        print(f"Network Error: {e}")
        return False
    return True

def extract_and_analyze():
    print("Analyzing PDF data...")
    with pdfplumber.open(LOCAL_FILE) as pdf:
        page_text = pdf.pages[0].extract_text()

        # look for a line with the information
        lines = page_text.split('\n')
        pattern = r"(LV Strip|Downtown|Boulder Strip)\s+([\d,]+)\s+([\d,]+)"
        match = re.findall(pattern, page_text)

        results = []
        for area, current, previous in match:
            curr_val = int(current.replace(',', ''))
            prev_val = int(previous.replace(',', ''))
            results.append({
                           "Area": area,
                           "Current_Win": curr_val,
                           "Prev_Win": prev_val
            })
           
        df = pd.DataFrame(results)
        df['Pct_Change'] = ((df['Current_Win'] - df['Prev_Win']) / df['Prev_Win']) * 100
        print(df)


if __name__ == "__main__":
    download_vegas_report()
    extract_and_analyze()
