import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load the data
df = pd.read_csv("ghana_ivory_cocoa_table.csv")

# Step 2: Filter data
ghana_df = df[df['Country'] == 'Ghana']
ivory_df = df[df['Country'] == "Côte d'Ivoire"]

# Step 3: Create 2x2 subplot
fig, axs = plt.subplots(2, 2, figsize=(14, 10))

# Panel 1: Ghana - Yield (Scatter)
axs[0, 0].scatter(ghana_df['Year'], ghana_df['Yield'])
axs[0, 0].set_title("Ghana - Yield by Year")
axs[0, 0].set_xlabel("Year")
axs[0, 0].set_ylabel("Yield (hg/ha)")
axs[0, 0].grid(True)

# Panel 2: Côte d'Ivoire - Yield (Scatter)
axs[0, 1].scatter(ivory_df['Year'], ivory_df['Yield'], color='orange')
axs[0, 1].set_title("Côte d'Ivoire - Yield by Year")
axs[0, 1].set_xlabel("Year")
axs[0, 1].set_ylabel("Yield (hg/ha)")
axs[0, 1].grid(True)

# Panel 3: Ghana - Area Harvested (Bar)
axs[1, 0].bar(ghana_df['Year'], ghana_df['Area harvested'])
axs[1, 0].set_title("Ghana - Area Harvested by Year")
axs[1, 0].set_xlabel("Year")
axs[1, 0].set_ylabel("Area harvested (ha)")
axs[1, 0].tick_params(axis='x', rotation=45)

# Panel 4: Côte d'Ivoire - Area Harvested (Bar)
axs[1, 1].bar(ivory_df['Year'], ivory_df['Area harvested'], color='green')
axs[1, 1].set_title("Côte d'Ivoire - Area Harvested by Year")
axs[1, 1].set_xlabel("Year")
axs[1, 1].set_ylabel("Area harvested (ha)")
axs[1, 1].tick_params(axis='x', rotation=45)

# Step 4: Save to PDF
plt.tight_layout()
plt.savefig("cocoa_combined_panels.pdf")  # This will be saved in your project folder
plt.close()

print("✅ Saved cocoa_combined_panels.pdf successfully!")
