# Change this path to your actual dataset location
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

warnings.filterwarnings("ignore")

print("===== TASK 01: Population Age Distribution Bar Chart =====")

# Change this path to your actual dataset location
# --- 1. Load Datasets ---
FILE_0_14 = r"C:\Users\SAAD\OneDrive\Desktop\powerbi\task1folder\API_SP.POP.0014.TO.ZS_DS2_en_csv_v2_22704.csv"
FILE_15_64 = r"C:\Users\SAAD\OneDrive\Desktop\powerbi\task1folder\API_SP.POP.1564.TO.ZS_DS2_en_csv_v2_136298.csv"
FILE_65_UP = r"C:\Users\SAAD\OneDrive\Desktop\powerbi\task1folder\API_SP.POP.65UP.TO.ZS_DS2_en_csv_v2_8582.csv"

country = input("Enter Country Name (e.g., India): ")
YEAR = "2022"

try:
    df_0_14 = pd.read_csv(FILE_0_14, header=2)
    df_15_64 = pd.read_csv(FILE_15_64, header=2)
    df_65_up = pd.read_csv(FILE_65_UP, header=2)
    print("Files loaded successfully.")
except Exception as e:
    print("❌ ERROR: One or more files are missing.")
    print("Details:", e)
    exit()

# --- 2. Extract Values for the Given Country ---
def get_value(df, c, y):
    if y not in df.columns:
        print(f"⚠ Year '{y}' not available. Using 2022 instead.")
        y = "2022"
    row = df[df["Country Name"] == c]
    if row.empty:
        print(f"❌ ERROR: Country '{c}' not found.")
        exit()
    return row[y].iloc[0]

v1 = get_value(df_0_14, country, YEAR)
v2 = get_value(df_15_64, country, YEAR)
v3 = get_value(df_65_up, country, YEAR)

print("\nExtracted Values:")
print(f"0–14 Years: {v1}%")
print(f"15–64 Years: {v2}%")
print(f"65+ Years : {v3}%")

# --- 3. Build DataFrame ---
plot_df = pd.DataFrame({
    "Age Group": ["0–14 Years", "15–64 Years", "65+ Years"],
    "Percentage": [v1, v2, v3]
})

print("\nData prepared for plotting.")

# --- 4. Plot Bar Chart ---
plt.figure(figsize=(10, 6))
sns.set_theme(style="whitegrid")

ax = sns.barplot(
    data=plot_df,
    x="Age Group",
    y="Percentage",
    palette=["#FFD700", "#007FFF", "#FF4136"]
)

ax.bar_label(ax.containers[0], fmt="%.1f%%")
plt.title(f"Population Age Distribution of {country} ({YEAR})", fontsize=16)
plt.ylabel("Percentage (%)")
plt.ylim(0, 100)

plt.show()

print("===== TASK 01 COMPLETE =====")
