# # Section B: MySQL
# # Database setup
# # Table name: day2_products
# # product_id	product_name	category	price	stock
# # 1	Mouse	Electronics	500	15
# # 2	Keyboard	Electronics	1200	8
# # 3	Notebook	Stationery	80	40
# # 4	Pen	Stationery	20	0
# # 5	Headphones	Electronics	1500	5
# # 6	Bag	Accessories	900	12
# # 7	Bottle	Accessories	350	0
# # 8	Monitor	Electronics	8500	3

# # Create table:
# # CREATE TABLE IF NOT EXISTS day2_products (
# #     product_id INT PRIMARY KEY,
# #     product_name VARCHAR(50),
# #     category VARCHAR(30),
# #     price DECIMAL(10,2),
# #     stock INT
# # );


# # Insert data:
# # INSERT IGNORE INTO day2_products VALUES
# # (1, 'Mouse', 'Electronics', 500, 15),
# # (2, 'Keyboard', 'Electronics', 1200, 8),
# # (3, 'Notebook', 'Stationery', 80, 40),
# # (4, 'Pen', 'Stationery', 20, 0),
# # (5, 'Headphones', 'Electronics', 1500, 5),
# # (6, 'Bag', 'Accessories', 900, 12),
# # (7, 'Bottle', 'Accessories', 350, 0),
# # (8, 'Monitor', 'Electronics', 8500, 3);


# # Q6. Find available affordable products
# # Display the product name and price of products that satisfy these conditions:
# # - Price is ₹1,000 or less.
# # - Stock is greater than zero.
# # - Sort by price in ascending order.

# # # mysql> select product_name ,price from day2_products where ((price<=1000) and (stock >0)) order by price;
# # # +--------------+--------+
# # # | product_name | price  |
# # # +--------------+--------+
# # # | Notebook     |  80.00 |
# # # | Mouse        | 500.00 |
# # # | Bag          | 900.00 |
# # # +--------------+--------+



# Q7. Find the top three most expensive electronics
# Display the product name and price of the three most expensive products belonging to the Electronics category.

# Expected Output:
# product_name	price
# Monitor	8500.00
# Headphones	1500.00
# Keyboard	1200.00

# Hint: Filter by category, sort by price in descending order and restrict the number of records.

# mysql> select product_name ,price from day2_products where (category='electronics') order by price desc limit 3;
# +--------------+---------+
# | product_name | price   |
# +--------------+---------+
# | Monitor      | 8500.00 |
# | Headphones   | 1500.00 |
# | Keyboard     | 1200.00 |
# +--------------+---------+
