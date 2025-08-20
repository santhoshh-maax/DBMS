USE CSE9175;
GO
CREATE FUNCTION dbo.fn_GetTotalItemsSoldByRestaurant
(
@RestaurantName VARCHAR(50)
)
RETURNS INT
AS
BEGIN
    DECLARE @TotalItems INT;

    SELECT @TotalItems = SUM(ITEMS_SOLD)
    FROM FOOD_LIST FL
    JOIN RESTAURANT R ON R.RESTAURANT_ID = FL.RESTAURANT_ID
    WHERE R.NAME = @RestaurantName;

    RETURN ISNULL(@TotalItems, 0);
END;


GO

CREATE PROCEDURE dbo.sp_GetFoodDetailsByRestaurantID
    @RestaurantID INT
AS
BEGIN
    SELECT 
        FD_NAME AS FoodItem,
        PRICE,
        ITEMS_SOLD
    FROM FOOD_LIST
    WHERE RESTAURANT_ID = @RestaurantID;
END;



EXEC dbo.sp_GetFoodDetailsByRestaurantID @RestaurantID = 1;

SELECT dbo.fn_GetTotalItemsSoldByRestaurant('PRIYA MESS') AS TotalItemsSold;



