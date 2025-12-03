import matplotlib.pyplot as plt

def plot_monthly_average(monthly_avg):
    plt.bar(monthly_avg.index, monthly_avg.values, color='skyblue')
    plt.title("Average Monthly Temperature")
    plt.xlabel("Month")
    plt.ylabel("Temperature (°C)")
    plt.show()

def plot_temperature_trend(df):
    plt.plot(df["Date"], df["Temperature"], color='orange')
    plt.title("Temperature Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.show()
