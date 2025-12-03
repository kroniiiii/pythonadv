from analysis import load_data, average_temperature, monthly_average, hottest_and_coldest_days
from visualization import plot_monthly_average, plot_temperature_trend

def main():
    df = load_data("data.csv")

    print("=== Average Temperature ===")
    avg_temp = average_temperature(df)
    print(f"Average Temperature: {avg_temp}°C")

    print("\n=== Monthly Average Temperatures ===")
    monthly_avg = monthly_average(df)
    print(monthly_avg)
    plot_monthly_average(monthly_avg)

    print("\n=== Hottest and Coldest Days ===")
    hottest, coldest = hottest_and_coldest_days(df)
    print(f"Hottest Day: {hottest['Date'].date()} ({hottest['Temperature']}°C)")
    print(f"Coldest Day: {coldest['Date'].date()} ({coldest['Temperature']}°C)")

    print("\n=== Temperature Trend ===")
    plot_temperature_trend(df)

if __name__ == "__main__":
    main()
