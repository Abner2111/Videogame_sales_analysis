SELECT 
  	year, 
    COUNT(Name) AS Games_Released, 
    SUM(Global_Sales) AS  Total_sales
FROM vgsales
WHERE Year IS NOT NULL
GROUP BY Year
ORDER BY Year;

-- Genre Regional Preference
SELECT 
    Genre, 
    SUM(NA_Sales) AS North_America, 
    SUM(JP_Sales) AS Japan, 
    SUM(EU_Sales) AS Europe
FROM vgsales
GROUP BY Genre
ORDER BY Japan DESC;

-- Publisher Dominance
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

-- Genre Profitability
SELECT 
    Genre, 
    COUNT(*) AS Number_of_Games,
    SUM(Global_Sales) AS Total_Global_Sales,
    AVG(Global_Sales) AS Average_Sales_Per_Game
FROM vgsales
GROUP BY Genre
ORDER BY Average_Sales_Per_Game DESC;

-- Cross-Platform Comparison - Grand Theft Auto V
SELECT 
    Name, 
    Platform, 
    Global_Sales
FROM vgsales
WHERE Name = 'Grand Theft Auto V'
ORDER BY Global_Sales DESC;

-- Top 10 Best-Selling Games of All Time
SELECT Name, Platform, Year, Global_Sales 
FROM vgsales 
ORDER BY Global_Sales DESC 
LIMIT 10;