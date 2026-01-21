import sqlite3
import csv
import os

csv_file = os.path.join(os.path.dirname(__file__), '..', 'vgsales.csv')
db_file = os.path.join(os.path.dirname(__file__), '..', 'vgsales.db')

conn = sqlite3.connect(db_file)
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS vgsales (
        Rank INTEGER,
        Name TEXT,
        Platform TEXT,
        Year TEXT,
        Genre TEXT,
        Publisher TEXT,
        NA_Sales REAL,
        EU_Sales REAL,
        JP_Sales REAL,
        Other_Sales REAL,
        Global_Sales REAL
    )
''')

cursor.execute('DELETE FROM vgsales')

with open(csv_file, 'r', encoding='utf-8') as file:
    csv_reader = csv.DictReader(file)
    
    rows_inserted = 0
    for row in csv_reader:
        cursor.execute('''
            INSERT INTO vgsales (Rank, Name, Platform, Year, Genre, Publisher, 
                                NA_Sales, EU_Sales, JP_Sales, Other_Sales, Global_Sales)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            row['Rank'],
            row['Name'],
            row['Platform'],
            row['Year'],
            row['Genre'],
            row['Publisher'],
            row['NA_Sales'],
            row['EU_Sales'],
            row['JP_Sales'],
            row['Other_Sales'],
            row['Global_Sales']
        ))
        rows_inserted += 1


conn.commit()
conn.close()

print("Done!")
