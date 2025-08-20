USE CSE9175



create table customer_orders(
    order_id int primary key,
	food_name varchar(50) not null,
	quantity varchar(50) not null,
	payment_status varchar(50) not null,
	coustumer_address varchar(50) not null,
	phone_no int unique,
	); 
insert into customer_orders(order_id,food_name,quantity,payment_status,coustumer_address,phone_no)
values(1,'idli',4,'paytm','kallur',1234514587), (2,'porata',5,'cash','karikudi',98456321), 
(3,'chapathi',3,'paytm','kaniyakumari',789632541), (4,'naan',5,'gpay','sivagangai',9857647),
(5,'grill chicken',1,'paytm','trichy',98575488);

EXEC sp_rename 'hotel', 'customer_orders';
SELECT * FROM customer_orderS;

ALTER TABLE customer_orders
ADD delivery_status VARCHAR(50) DEFAULT 'pending';

TRUNCATE TABLE customer_orders;
SELECT * FROM customer_orderS;

DELETE FROM customer_orders
WHERE order_id = 3;

DROP TABLE customer_orders;

 