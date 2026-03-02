import pandas as pd
def analyze_vegas_economy(file_path):
    try:
        df = pd.read_csv(file_path)

        # Calculate market share
        df['Strip_Share'] = (df['Strip_Revenue_millions'] / (df['Strip_Revenue_Millions'] + df['Strip_Revenue_Millions'])) * 100
        return df
    except FileNotFoundError:
        print("Error: Ensure your CSV file is in the same folder!")

if __name__ == "__main__":
    results = analyze_vegas_economy('gaming_data.csv')
    print(results)

