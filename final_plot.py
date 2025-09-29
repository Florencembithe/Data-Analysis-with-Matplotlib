import pandas as pd
import matplotlib.pyplot as plt

# Load the processed CSV
df = pd.read_csv("ghana_ivory_cocoa_table.csv")

# Filter for each country
ghana_df = df[df['Country'] == 'Ghana']
ivory_df = df[df['Country'] == "Côte d'Ivoire"]

# Create the 2x2 plot layout
fig, axs = plt.subplots(2, 2, figsize=(14, 10))

# === Subplot 1: Ghana - Yield (Scatter) ===
axs[0, 0].scatter(ghana_df['Year'], ghana_df['Yield'], color='royalblue')
axs[0, 0].set_title("Ghana - Yield per Year", fontsize=12)
axs[0, 0].set_xlabel("Year")
axs[0, 0].set_ylabel("Yield (hg/ha)")
axs[0, 0].grid(True)

# === Subplot 2: Côte d'Ivoire - Yield (Scatter) ===
axs[0, 1].scatter(ivory_df['Year'], ivory_df['Yield'], color='darkorange')
axs[0, 1].set_title("Côte d'Ivoire - Yield per Year", fontsize=12)
axs[0, 1].set_xlabel("Year")
axs[0, 1].set_ylabel("Yield (hg/ha)")
axs[0, 1].grid(True)

# === Subplot 3: Ghana - Area Harvested (Bar) ===
axs[1, 0].bar(ghana_df['Year'], ghana_df['Area harvested'], color='mediumseagreen')
axs[1, 0].set_title("Ghana - Area Harvested", fontsize=12)
axs[1, 0].set_xlabel("Year")
axs[1, 0].set_ylabel("Area harvested (ha)")
axs[1, 0].tick_params(axis='x', rotation=45)

# === Subplot 4: Côte d'Ivoire - Area Harvested (Bar) ===
axs[1, 1].bar(ivory_df['Year'], ivory_df['Area harvested'], color='indianred')
axs[1, 1].set_title("Côte d'Ivoire - Area Harvested", fontsize=12)
axs[1, 1].set_xlabel("Year")
axs[1, 1].set_ylabel("Area harvested (ha)")
axs[1, 1].tick_params(axis='x', rotation=45)

# === Overall Title ===
fig.suptitle("Cocoa Production Analysis for Ghana and Côte d'Ivoire", fontsize=16, fontweight='bold')

# === Save to PDF ===
plt.tight_layout(rect=[0, 0, 1, 0.96])  # Leave space for overall title
plt.savefig("annotated_cocoa_plots.pdf")
plt.close()

print("✅ Saved 'annotated_cocoa_plots.pdf' with titles, labels, and custom colors.")
