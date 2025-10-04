"""
EasyPlot: A simple open-source tool to create plots from CSV files.
Author: Your Name
GitHub: https://github.com/your-username/EasyPlot
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def plot_from_csv(filename):
    # Load dataset
    df = pd.read_csv(filename)
    print("✅ Data Loaded Successfully!")
    print(df.head())  # show first 5 rows

    # Set theme
    sns.set_theme(style="whitegrid")

    # Plot numeric columns only
    numeric_cols = df.select_dtypes(include=['int64','float64']).columns

    for col in numeric_cols:
        plt.figure(figsize=(6,4))
        sns.lineplot(x=df.index, y=df[col], marker="o")
        plt.title(f"Line Plot of {col}")
        plt.xlabel("Index")
        plt.ylabel(col)
        plt.tight_layout()
        plt.savefig(f"{col}_plot.png")  # Save as image
        plt.close()
        print(f"📊 Saved {col}_plot.png")

if __name__ == "__main__":
    filename = "sample.csv"  # Example file
    plot_from_csv(filename)
