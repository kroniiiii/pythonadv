import pandas as pd

def load_data(file_path):
    df = pd.read_csv(file_path, parse_dates=["Date"])
    return df

def average_temperature(df):
    return round(df["Temperature"].mean(), 2)

def monthly_average(df):
    df["Month"] = df["Date"].dt.month
    return df.groupby("Month")["Temperature"].mean()

def hottest_and_coldest_days(df):
    hottest = df.loc[df["Temperature"].idxmax()]
    coldest = df.loc[df["Temperature"].idxmin()]
    return hottest, coldest
