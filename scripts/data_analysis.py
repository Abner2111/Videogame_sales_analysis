import sqlite3
import csv
import os
import matplotlib.pyplot as plt
import pandas as pd

db_file = os.path.join(os.path.dirname(__file__), '..', 'vgsales.db')
conn = sqlite3.connect(db_file)
cursor = conn.cursor()



# Query 1: Market Trend Over Time
market_trend = cursor.execute('''
SELECT 
    Year, 
    COUNT(Name) AS Games_Released, 
    SUM(Global_Sales) AS  Total_Global_Sales
FROM vgsales
WHERE Year IS NOT NULL
GROUP BY Year
ORDER BY Year;
''').fetchall()


# Query 2: Regional Preference
regional_preference = cursor.execute('''
SELECT 
    Genre, 
    SUM(NA_Sales) AS North_America, 
    SUM(JP_Sales) AS Japan, 
    SUM(EU_Sales) AS Europe
FROM vgsales
GROUP BY Genre
ORDER BY Japan DESC; 
''').fetchall()



# Query 3: Platform Publisher Dominance
platform_publisher_dominance = cursor.execute('''
SELECT 
    Publisher, 
    SUM(Global_Sales) AS Total_Sales,
    COUNT(Name) AS Total_Titles,
    SUM(Global_Sales) / COUNT(Name) AS Sales_Per_Title
FROM vgsales
GROUP BY Publisher
HAVING COUNT(Name) > 10
ORDER BY Total_Sales DESC
LIMIT 10;
''').fetchall()


# Query 4: Genre Profitability
genre_profitability = cursor.execute('''
SELECT 
    Genre, 
    COUNT(*) AS Number_of_Games,
    SUM(Global_Sales) AS Total_Global_Sales,
    AVG(Global_Sales) AS Average_Sales_Per_Game
FROM vgsales
GROUP BY Genre
ORDER BY Average_Sales_Per_Game DESC;
''').fetchall()


# Query 5: Cross-Platform Comparison - Grand Theft Auto V
cross_platform_comparison = cursor.execute('''
SELECT 
    Name, 
    Platform, 
    Global_Sales
FROM vgsales
WHERE Name = 'Grand Theft Auto V'
ORDER BY Global_Sales DESC;
''').fetchall()

#Query 6: Top 10 Best-Selling Games of All Time
top_10_best_selling_games = cursor.execute('''
SELECT Name, Platform, Year, Global_Sales 
FROM vgsales 
ORDER BY Global_Sales DESC 
LIMIT 10;''').fetchall()

conn.close()

# Data Visualizations with Matplotlib

# 1. Market Trend Over Time - Line Chart
years = [row[0] for row in market_trend]
games_released = [row[1] for row in market_trend]
total_sales = [row[2] for row in market_trend]

fig, ax1 = plt.subplots(figsize=(12, 6))
color = 'tab:blue'
ax1.set_xlabel('Year', fontsize=12)
ax1.set_ylabel('Games Released', color=color, fontsize=12)
ax1.plot(years, games_released, color=color, marker='o', linewidth=2)
ax1.tick_params(axis='y', labelcolor=color)
ax1.grid(True, alpha=0.3)

ax2 = ax1.twinx()
color = 'tab:red'
ax2.set_ylabel('Total Global Sales (in millions)', color=color, fontsize=12)
ax2.plot(years, total_sales, color=color, marker='s', linewidth=2)
ax2.tick_params(axis='y', labelcolor=color)

plt.title('Video Game Market Trend Over Time', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('market_trend.png', dpi=300, bbox_inches='tight')
plt.show()

# 2. Regional Preference - Stacked Bar Chart
genres = [row[0] for row in regional_preference]
na_sales = [row[1] for row in regional_preference]
jp_sales = [row[2] for row in regional_preference]
eu_sales = [row[3] for row in regional_preference]

fig, ax = plt.subplots(figsize=(12, 8))
x_pos = range(len(genres))
width = 0.6

p1 = ax.barh(x_pos, na_sales, width, label='North America', color='#1f77b4')
p2 = ax.barh(x_pos, jp_sales, width, left=na_sales, label='Japan', color='#ff7f0e')
p3 = ax.barh(x_pos, eu_sales, width, left=[na_sales[i] + jp_sales[i] for i in range(len(genres))], label='Europe', color='#2ca02c')

ax.set_ylabel('Genre', fontsize=12)
ax.set_xlabel('Sales (in millions)', fontsize=12)
ax.set_title('Regional Sales Preference by Genre', fontsize=14, fontweight='bold')
ax.set_yticks(x_pos)
ax.set_yticklabels(genres)
ax.legend(loc='lower right')
ax.grid(True, axis='x', alpha=0.3)

plt.tight_layout()
plt.savefig('regional_preference.png', dpi=300, bbox_inches='tight')
plt.show()

# 3. Platform Publisher Dominance - Bar Chart
publishers = [row[0] for row in platform_publisher_dominance]
total_sales = [row[1] for row in platform_publisher_dominance]
sales_per_title = [row[3] for row in platform_publisher_dominance]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# Total Sales
colors = plt.cm.viridis(range(len(publishers)))
ax1.bar(range(len(publishers)), total_sales, color=colors)
ax1.set_xlabel('Publisher', fontsize=12)
ax1.set_ylabel('Total Sales (in millions)', fontsize=12)
ax1.set_title('Top 10 Publishers by Total Sales', fontsize=14, fontweight='bold')
ax1.set_xticks(range(len(publishers)))
ax1.set_xticklabels(publishers, rotation=45, ha='right')
ax1.grid(True, axis='y', alpha=0.3)

# Sales Per Title
ax2.bar(range(len(publishers)), sales_per_title, color=colors)
ax2.set_xlabel('Publisher', fontsize=12)
ax2.set_ylabel('Average Sales Per Title (in millions)', fontsize=12)
ax2.set_title('Top 10 Publishers by Sales Per Title', fontsize=14, fontweight='bold')
ax2.set_xticks(range(len(publishers)))
ax2.set_xticklabels(publishers, rotation=45, ha='right')
ax2.grid(True, axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('publisher_dominance.png', dpi=300, bbox_inches='tight')
plt.show()

# 4. Genre Profitability - Bar Chart with Line
genres = [row[0] for row in genre_profitability]
num_games = [row[1] for row in genre_profitability]
avg_sales = [row[3] for row in genre_profitability]

fig, ax1 = plt.subplots(figsize=(12, 6))
x_pos = range(len(genres))

color = 'tab:blue'
ax1.bar(x_pos, avg_sales, color=color, alpha=0.7, label='Avg Sales Per Game')
ax1.set_xlabel('Genre', fontsize=12)
ax1.set_ylabel('Average Sales Per Game (in millions)', color=color, fontsize=12)
ax1.tick_params(axis='y', labelcolor=color)
ax1.set_xticks(x_pos)
ax1.set_xticklabels(genres, rotation=45, ha='right')
ax1.grid(True, axis='y', alpha=0.3)

ax2 = ax1.twinx()
color = 'tab:red'
ax2.plot(x_pos, num_games, color=color, marker='o', linewidth=2, markersize=8, label='Number of Games')
ax2.set_ylabel('Number of Games', color=color, fontsize=12)
ax2.tick_params(axis='y', labelcolor=color)

plt.title('Genre Profitability Analysis', fontsize=14, fontweight='bold')
fig.legend(loc='upper right', bbox_to_anchor=(0.9, 0.9))
plt.tight_layout()
plt.savefig('genre_profitability.png', dpi=300, bbox_inches='tight')
plt.show()

# 5. Cross-Platform Comparison - Bar Chart
platforms = [row[1] for row in cross_platform_comparison]
gta_sales = [row[2] for row in cross_platform_comparison]

plt.figure(figsize=(10, 6))
plt.bar(platforms, gta_sales, color='#2ecc71', edgecolor='black', linewidth=1.5)
plt.xlabel('Platform', fontsize=12)
plt.ylabel('Global Sales (in millions)', fontsize=12)
plt.title('Grand Theft Auto V - Sales Across Platforms', fontsize=14, fontweight='bold')
plt.xticks(rotation=45, ha='right')
plt.grid(True, axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('gta_cross_platform.png', dpi=300, bbox_inches='tight')
plt.show()


#5. Top 10 Best-Selling Games of All Time - Bar Chart
games = [row[0] for row in top_10_best_selling_games]
platforms = [row[1] for row in top_10_best_selling_games]
global_sales = [row[3] for row in top_10_best_selling_games]
plt.figure(figsize=(12, 6))
bars = plt.bar(games, global_sales, color=plt.cm.plasma(range(len(games))))
plt.xlabel('Game', fontsize=12)
plt.ylabel('Global Sales (in millions)', fontsize=12)
plt.title('Top 10 Best-Selling Games of All Time', fontsize=14, weight='bold')
plt.xticks(rotation=45, ha='right')
plt.grid(True, axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('top_10_best_selling_games.png', dpi=300, bbox_inches='tight')
plt.show()