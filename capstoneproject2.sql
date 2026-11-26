DROP TABLE IF EXISTS Restaurants;
CREATE TABLE Restaurants(
name TEXT,
neighbourhood TEXT,
cuisine TEXT,
review REAL, 
price TEXT,
health TEXT);
INSERT INTO Restaurants
VALUES
("MIC", "Brooklyn", "Canadian", 3.9, "$$", "B"),
("Marios Kitchen", "Downtown", "Italian", 4.7, "$$$", "A"),
("Kelseys", "Midtown", "Candian", 4.2, "$$", "A"),
("DelightFull", "Uptown", "Chinese", 4.0, "$$", "A"),
("MAMAS COOKING", "Brooklyn", "Jamaican", 3.8, "$$", "B"),
("Hungry Gremlins", "Queens", "Pizza", 2.5, "$", ""),
("Olive Garden", "Midtown", "Italian", 4.8, "$$$$", "A"),
("Dominos", "Uptown", "Pizza", 3.2, "$$", "B"),
("Little Ceasers", "Downtown", "Greek", 2.0, "$", "");

SELECT DISTINCT neighbourhood
FROM Restaurants;
SELECT DISTINCT cuisine
FROM Restaurants;
SELECT * FROM Restaurants
WHERE cuisine = "Chinese";
SELECT * FROM Restaurants
WHERE review >= 4.0;
SELECT * FROM Restaurants
WHERE cuisine = "Italian" 
AND price = "$$$";
SELECT * FROM Restaurants
WHERE cuisine = "Italian" 
AND price = "$$$";
SELECT * FROM Restaurants
WHERE name LIKE "MAMAS%";
SELECT * FROM Restaurants
WHERE neighbourhood = "Up"  OR "";
SELECT * FROM Restaurants
WHERE neighborhood = "Midtown" OR "Downtown" Or "Chinatown";
SELECT * FROM Restaurants
WHERE health = "";
SELECT health 
FROM Restaurants
ORDER BY health DESC
LIMIT 4;
