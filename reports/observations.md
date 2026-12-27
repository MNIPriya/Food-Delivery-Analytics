#  Dataset Understanding

## 1. Dataset Overview

| Dataset | Number of Rows | Number of Columns |
|---|---:|---:|
| Orders | 50,000 | 18 |
| Customers | 5,000 | 4 |
| Restaurants | 800 | 8 |

## 2. Data-Quality Observations

**1. Which dataset has the most missing values?**

The Orders dataset has the most missing values, with 3,034 missing entries.

The Customers and Restaurants datasets have no missing values.

**2. Which dataset has duplicate records?**

None of the three datasets contains duplicate records based on the initial inspection.

**3. Which columns have missing values?**

The following columns in the Orders dataset contain missing values:
- `driver_id`
- `delivery_time_min`
- `delivery_rating`

**4. Did you find any unexpected data types?**

No unexpected data types were identified during the initial dataset inspection.

## 3. Column Understanding

### Important ID Columns

- Orders: `order_id`, `customer_id`, `restaurant_id`
- Customers: `customer_id`
- Restaurants: `restaurant_id`

### Numerical Columns

- Orders: `delivery_fee`, `order_value`, `discount`, `distance_km`, `delivery_time_min`, `delivery_rating`
- Customers: No numerical business measures identified. `customer_id` is an identifier.
- Restaurants: `lat`, `lon`, `price_for_two`, `rating`, `prep_time_min`

### Categorical Columns

- Orders: `cuisine`, `promo_code`, `traffic_condition`, `driver_id`, `weather`, `status`, `is_weekend`
- Customers: `zone`, `loyalty_tier`
- Restaurants: `cuisines`, `zone`

### Date and Time Columns

- Orders: `order_date`, `order_hour`
- Customers: `signup_date`
- Restaurants: No date or time columns identified. `prep_time_min` represents preparation duration in minutes.

## 4. Table Relationships

**1. What could be the primary key of the Orders table?**

`order_id` is the potential primary key because it uniquely identifies each order.

**2. What could be the primary key of the Customers table?**

`customer_id` is the potential primary key because it uniquely identifies each customer.

**3. What could be the primary key of the Restaurants table?**

`restaurant_id` is the potential primary key because it uniquely identifies each restaurant.

**4. Which columns could connect the three tables?**

The tables can potentially be connected using the following relationships:

- `orders.customer_id` → `customers.customer_id`
- `orders.restaurant_id` → `restaurants.restaurant_id`

The Orders table acts as the central transaction table connecting customer and restaurant information.

These relationships must be verified through uniqueness and foreign-key checks.

## 5. Business Understanding

**1. Which columns could help calculate total revenue?**

- `order_value`
- `discount`
- `delivery_fee`
- `status`

These columns can help calculate order revenue after defining the appropriate business rules.

**2. Which columns could help measure delivery performance?**

- `delivery_time_min`
- `distance_km`
- `traffic_condition`
- `status`
- `prep_time_min`

**3. Which columns could help analyse customer behaviour?**

- `customer_id`
- `order_date`
- `order_value`
- `loyalty_tier`
- `zone`

**4. Which columns could help compare restaurant performance?**

- `restaurant_id`
- `cuisines`
- `rating`
- `order_value`
- `prep_time_min`
- `zone`

## 6. Initial Observations

1. The Orders dataset contains 50,000 records and acts as the central transaction dataset.
2. The Orders dataset has the highest number of missing values, with 3,034 missing entries.
3. The Customers dataset contains 5,000 records and has no missing values.
4. The Restaurants dataset contains 800 records and includes geographical information through latitude and longitude.
5. Customer and restaurant information can potentially be connected to orders using their respective ID columns.

These observations are based on the initial dataset inspection. Further analysis is required to identify actual business trends.

## 7.  Conclusion

It helped me understand the structure of the three datasets, identify important columns, examine missing values and duplicates, and understand potential relationships between the tables.

I also identified useful columns for analysing revenue, customer behaviour, restaurant performance and delivery efficiency.

The next step is to verify primary-key and foreign-key relationships before proceeding to data cleaning.