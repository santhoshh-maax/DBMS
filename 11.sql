USE CSE9175

CREATE TABLE RestaurantNode (
  RESTAURANT_ID INT PRIMARY KEY,
  NAME VARCHAR(50),
  LOCATION VARCHAR(50)
) AS NODE;


CREATE TABLE FoodItemNode (
  FD_NAME VARCHAR(50),
  PRICE VARCHAR(20),
  ITEMS_SOLD INT
) AS NODE;


CREATE TABLE Sells AS EDGE;


INSERT INTO RestaurantNode VALUES (1, 'Dominos', 'Chennai');
INSERT INTO RestaurantNode VALUES (2, 'KFC', 'Bangalore');


INSERT INTO FoodItemNode VALUES ('Pizza', '200', 50);
INSERT INTO FoodItemNode VALUES ('Zinger Burger', '180', 70);


INSERT INTO Sells
VALUES (
  (SELECT $node_id FROM RestaurantNode WHERE NAME = 'Dominos'),
  (SELECT $node_id FROM FoodItemNode WHERE FD_NAME = 'Pizza')
);

-- Connect KFC to Zinger Burger
INSERT INTO Sells
VALUES (
  (SELECT $node_id FROM RestaurantNode WHERE NAME = 'KFC'),
  (SELECT $node_id FROM FoodItemNode WHERE FD_NAME = 'Zinger Burger')
);

SELECT R.NAME AS Restaurant, F.FD_NAME AS FoodItem, F.PRICE
FROM RestaurantNode R, Sells S, FoodItemNode F
WHERE MATCH(R-(S)->F);



CREATE TABLE RestaurantAttributes (
  RESTAURANT_ID INT,
  AttributeName VARCHAR(50),
  AttributeValue VARCHAR(100),
  FOREIGN KEY (RESTAURANT_ID) REFERENCES RESTAURANT(RESTAURANT_ID)
);


INSERT INTO RestaurantAttributes(RESTAURANT_ID, AttributeName, AttributeValue)
VALUES
(999, 'Cuisine', 'Italian'),
(999, 'Rating', '4.5'),
(999, 'Popular Item', 'Pizza');




INSERT INTO RESTAURANT(RESTAURANT_ID,NAME,LOCATION )
VALUES (999, 'Dominos', 'Chennai');


INSERT INTO FOOD_LIST(RESTAURANT_ID,FD_NAME,PRICE,ITEMS_SOLD)
VALUES (999,'Pizza', '200', 50);



SELECT R.NAME, A.AttributeName, A.AttributeValue
FROM RestaurantAttributes A
JOIN RESTAURANT R ON A.RESTAURANT_ID = R.RESTAURANT_ID
WHERE R.NAME = 'Dominos';


SELECT 
  R.RESTAURANT_ID,
  R.NAME,
  R.LOCATION,
  (
    SELECT 
      FD_NAME, 
      PRICE, 
      ITEMS_SOLD
    FROM FOOD_LIST F
    WHERE F.RESTAURANT_ID = R.RESTAURANT_ID
    FOR JSON PATH
  ) AS FOOD_ITEMS
FROM RESTAURANT R
WHERE R.RESTAURANT_ID = 999
FOR JSON PATH, ROOT('Restaurant');





