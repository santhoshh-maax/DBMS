USE CSE9175;


CREATE XML SCHEMA COLLECTION RestaurantSchema AS N'
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">
  <xs:element name="FoodList">
    <xs:complexType>
      <xs:sequence>
        <xs:element name="Food" maxOccurs="unbounded" minOccurs="1">
          <xs:complexType>
            <xs:sequence>
              <xs:element name="FoodName" type="xs:string"/>
              <xs:element name="Price" type="xs:int"/>
              <xs:element name="ItemsSold" type="xs:int"/>
            </xs:sequence>
          </xs:complexType>
        </xs:element>
      </xs:sequence>
    </xs:complexType>
  </xs:element>
</xs:schema>';


CREATE TABLE FoodXML (
    ID INT PRIMARY KEY,
    FoodDetails XML(RestaurantSchema)
);

INSERT INTO FoodXML VALUES (1, 
N'<FoodList>
    <Food>
        <FoodName>porata</FoodName>
        <Price>15</Price>
        <ItemsSold>200</ItemsSold>
    </Food>
    <Food>
        <FoodName>idli</FoodName>
        <Price>5</Price>
        <ItemsSold>180</ItemsSold>
    </Food>
    <Food>
        <FoodName>fried rice</FoodName>
        <Price>90</Price>
        <ItemsSold>30</ItemsSold>
    </Food>

	<Food>
        <FoodName>fried rice</FoodName>
        <Price>90</Price>
        <ItemsSold>30</ItemsSold>
    </Food>

	<Food>
        <FoodName>noodels</FoodName>
        <Price>100</Price>
        <ItemsSold>35</ItemsSold>
    </Food>

	<Food>
        <FoodName>biriyani</FoodName>
        <Price>120</Price>
        <ItemsSold>40</ItemsSold>
    </Food>

	<Food>
        <FoodName>dosa</FoodName>
        <Price>30</Price>
        <ItemsSold>60</ItemsSold>
    </Food>
</FoodList>');

DECLARE @xmlData XML;

SET @xmlData = 
N'<FoodList>
    <Food>
        <FoodName>puri</FoodName>
        <Price>20</Price>
        <ItemsSold>90</ItemsSold>
    </Food>
    <Food>
        <FoodName>upma</FoodName>
        <Price>10</Price>
        <ItemsSold>75</ItemsSold>
    </Food>
</FoodList>';

BEGIN TRY
    INSERT INTO FoodXML (ID, FoodDetails)
    VALUES (2, @xmlData);  -- Use unique ID
    PRINT 'XML inserted successfully';
END TRY
BEGIN CATCH
    PRINT 'XML validation failed. Insertion aborted.';
    PRINT ERROR_MESSAGE();
END CATCH;
GO

SELECT 
		F.ID,
		X.f.value('(FoodName)[1]', 'VARCHAR(50)') AS FoodName,
		X.f.value('(Price)[1]', 'INT') AS Price,
		X.f.value('(ItemsSold)[1]', 'INT') AS ItemsSold
	FROM 
		FoodXML F
	CROSS APPLY 
		F.FoodDetails.nodes('/FoodList/Food') AS X(f);

SELECT 
    F.ID,
    X.f.value('(FoodName)[1]', 'VARCHAR(50)') AS FoodName
FROM 
    FoodXML F
CROSS APPLY 
    F.FoodDetails.nodes('/FoodList/Food') AS X(f);



UPDATE FoodXML
SET FoodDetails.modify('delete /FoodList/Food[FoodName="idli"]')
WHERE ID = 1;

SELECT 
    F.ID,
    F.FoodDetails.query('
        <FoodList>
            {for $food in /FoodList/Food
            return <Food>
                    <FoodName>{$food/FoodName}</FoodName>
                    <Price>{$food/Price}</Price>
                    <ItemsSold>{$food/ItemsSold}</ItemsSold>
                </Food>
            }
        </FoodList>') AS TransformedFoodList
FROM 
    FoodXML F
WHERE F.ID = 1;

CREATE PRIMARY XML INDEX IX_FoodDetails ON FoodXML(FoodDetails);

SELECT 
    F.ID,
    F.FoodDetails.query('
        for $food in /FoodList/Food
        return <Food>{ $food }</Food>
    ') AS FoodData
FROM 
    FoodXML F;

	SELECT 
    X.f.value('(FoodName)[1]', 'VARCHAR(50)') AS FoodName,
    X.f.value('(Price)[1]', 'INT') AS Price,
    X.f.value('(ItemsSold)[1]', 'INT') AS ItemsSold
FROM 
    FoodXML F
CROSS APPLY 
    F.FoodDetails.nodes('/FoodList/Food') AS X(f);

	SELECT FoodDetails AS FoodXML
FROM FoodXML
WHERE ID = 1
FOR XML PATH('FoodList');








