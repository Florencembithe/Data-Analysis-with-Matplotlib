import pandas as pd
import matplotlib.pyplot as plt

# Load the combined table
df = pd.read_csv("ghana_ivory_cocoa_table.csv")

# Separate data for each country
ghana_df = df[df['Country'] == 'Ghana']
ivory_df = df[df['Country'] == "Côte d'Ivoire"]

# ------------------------
# SCATTER PLOT: Year vs Yield
# ------------------------

# Ghana - Yield over Years
plt.figure(figsize=(10, 5))
plt.scatter(ghana_df['Year'], ghana_df['Yield'])
plt.title("Ghana - Cocoa Yield Over Years")
plt.xlabel("Year")
plt.ylabel("Yield (hg/ha)")
plt.grid(True)
plt.tight_layout()
plt.show()

# Côte d'Ivoire - Yield over Years
plt.figure(figsize=(10, 5))
plt.scatter(ivory_df['Year'], ivory_df['Yield'], color='orange')
plt.title("Côte d'Ivoire - Cocoa Yield Over Years")
plt.xlabel("Year")
plt.ylabel("Yield (hg/ha)")
plt.grid(True)
plt.tight_layout()
plt.show()

# ------------------------
# BAR CHART: Area Harvested by Year
# ------------------------

# Ghana - Area Harvested
plt.figure(figsize=(10, 5))
plt.bar(ghana_df['Year'], ghana_df['Area harvested'])
plt.title("Ghana - Area Harvested Over Years")
plt.xlabel("Year")
plt.ylabel("Area harvested (ha)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Côte d'Ivoire - Area Harvested
plt.figure(figsize=(10, 5))
plt.bar(ivory_df['Year'], ivory_df['Area harvested'], color='green')
plt.title("Côte d'Ivoire - Area Harvested Over Years")
plt.xlabel("Year")
plt.ylabel("Area harvested (ha)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

from matplotlib.backends.backend_pdf import PdfPages

with PdfPages("cocoa_plots.pdf") as pdf:

    # Ghana - Yield (scatter)
    plt.figure(figsize=(10, 5))
    plt.scatter(ghana_df['Year'], ghana_df['Yield'])
    plt.title("Ghana - Cocoa Yield Over Years")
    plt.xlabel("Year")
    plt.ylabel("Yield (hg/ha)")
    plt.grid(True)
    plt.tight_layout()
    pdf.savefig()
    plt.close()

    # Ivory Coast - Yield (scatter)
    plt.figure(figsize=(10, 5))
    plt.scatter(ivory_df['Year'], ivory_df['Yield'], color='orange')
    plt.title("Côte d'Ivoire - Cocoa Yield Over Years")
    plt.xlabel("Year")
    plt.ylabel("Yield (hg/ha)")
    plt.grid(True)
    plt.tight_layout()
    pdf.savefig()
    plt.close()

    # Ghana - Area (bar)
    plt.figure(figsize=(10, 5))
    plt.bar(ghana_df['Year'], ghana_df['Area harvested'])
    plt.title("Ghana - Area Harvested Over Years")
    plt.xlabel("Year")
    plt.ylabel("Area harvested (ha)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    pdf.savefig()
    plt.close()

    # Ivory Coast - Area (bar)
    plt.figure(figsize=(10, 5))
    plt.bar(ivory_df['Year'], ivory_df['Area harvested'], color='green')
    plt.title("Côte d'Ivoire - Area Harvested Over Years")
    plt.xlabel("Year")
    plt.ylabel("Area harvested (ha)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    pdf.savefig()
    plt.close()
