import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import geopandas as gpd
from shapely.geometry import Point
# --- 1. Synthetic Data Generation ---
# Generate synthetic data for store locations, sales, customer density, and competitor proximity
np.random.seed(42)  # for reproducibility
num_stores = 50
store_data = {
    'StoreID': range(1, num_stores + 1),
    'Longitude': np.random.uniform(-122.5, -122, num_stores),
    'Latitude': np.random.uniform(37.7, 37.8, num_stores),
    'Sales': np.random.randint(10000, 100000, num_stores),
    'CustomerDensity': np.random.randint(100, 1000, num_stores),
    'CompetitorProximity': np.random.randint(0, 500, num_stores) # in meters
}
df_stores = pd.DataFrame(store_data)
# Create shapely points for geospatial analysis
df_stores['geometry'] = df_stores.apply(lambda row: Point(row['Longitude'], row['Latitude']), axis=1)
gdf_stores = gpd.GeoDataFrame(df_stores, geometry='geometry', crs="EPSG:4326")
# --- 2. Analysis ---
# Calculate profitability metrics (example: profit margin)
df_stores['ProfitMargin'] = (df_stores['Sales'] - (df_stores['Sales'] * 0.25)) #Example cost of 25%
# Identify underperforming stores (example: bottom 20%)
underperforming_stores = df_stores.nsmallest(int(0.2 * num_stores), 'ProfitMargin')
# Identify potential locations for new stores (example: high customer density, low competitor proximity)
potential_locations = df_stores[(df_stores['CustomerDensity'] > 700) & (df_stores['CompetitorProximity'] < 100)]
# --- 3. Visualization ---
# Create a map showing store locations, sales, and competitor proximity
fig, ax = plt.subplots(1, 1, figsize=(10, 8))
gdf_stores.plot(column='Sales', cmap='viridis', legend=True, ax=ax, markersize=50)
ax.set_title('Store Locations and Sales')
plt.savefig('store_locations.png')
print("Plot saved to store_locations.png")
# Create a scatter plot showing the relationship between customer density and sales
plt.figure(figsize=(8, 6))
plt.scatter(df_stores['CustomerDensity'], df_stores['Sales'])
plt.xlabel('Customer Density')
plt.ylabel('Sales')
plt.title('Customer Density vs. Sales')
plt.savefig('customer_density_vs_sales.png')
print("Plot saved to customer_density_vs_sales.png")
# --- 4. Recommendations ---
# Print summary of recommendations
print("\nRecommendations:")
print("Underperforming stores to consider closing:", underperforming_stores['StoreID'].tolist())
print("Potential locations for new stores (based on high customer density and low competitor proximity):")
print(potential_locations[['StoreID', 'Longitude', 'Latitude', 'CustomerDensity', 'CompetitorProximity']])