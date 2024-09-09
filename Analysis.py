# Data Analysis
import pandas as pd

file_path = "all_apps_wide_2024-09-06.csv"
df = pd.read_csv(file_path)

print(df.head())
print(df.describe())
print(df.columns.tolist())

# Drop observations where 'participant._index_in_pages' is not equal to 14 -people who did not finish-
df_filtered = df[df['participant._index_in_pages'] == 14]

# Calculate the number of observations before and after filtering
original_count = len(df)
filtered_count = len(df_filtered)
# Calculate how many observations were dropped
observations_dropped = original_count - filtered_count
print(observations_dropped)
