import pandas as pd

# Step 1: Load the CSV
df = pd.read_csv("cocoa_data.csv")

# Step 2: Filter for Cocoa beans only
df = df[df['Item'] == 'Cocoa, beans']

# Step 3: Filter for Ghana and Côte d'Ivoire
df = df[df['Area'].isin(['Ghana', "Côte d'Ivoire"])]

# Step 4: Pivot the table so each row has the year, country, and the three values
pivot = df.pivot_table(
    index=['Area', 'Year'],
    columns='Element',
    values='Value'
).reset_index()

# Step 5: Rename and keep only the columns we need
pivot = pivot.rename(columns={
    'Area': 'Country',
    'Area harvested': 'Area harvested',
    'Yield': 'Yield',
    'Production': 'Production'
})

# Step 6: Final table with desired columns
final_table = pivot[['Country', 'Year', 'Area harvested', 'Yield', 'Production']]

# Step 7: Save as CSV
final_table.to_csv("ghana_ivory_cocoa_table.csv", index=False)

# Optional: Preview
print("✅ Table saved successfully as 'ghana_ivory_cocoa_table.csv'")
print(final_table.head(10))
