# Project Report – Simple E-commerce Store

## Introduction
This project is a basic online shopping website where customers can view products, add them to a cart and place orders.

## Objectives
- Display products and product information.
- Provide shopping cart operations.
- Process customer orders.
- Store products, users and orders in a database.

## Requirements
**Software:** Python 3.10+, Django 5.x, SQLite, HTML5, CSS3, VS Code and a modern browser.
**Hardware:** Computer with 4 GB RAM recommended and at least 500 MB free storage.

## Modules
1. Product module – product listing and details.
2. Cart module – add and remove items using session storage.
3. Checkout module – collect customer details and place orders.
4. Order module – save order items, calculate total and update stock.
5. Authentication module – registration, login and logout.

## Database Design
- Product: name, description, price, image URL and stock.
- Order: user, customer name, email, address, total, status and date.
- OrderItem: order, product, quantity and price at purchase time.
- Django User: account and authentication information.

## Testing / Expected Output
- Product page displays products entered through Django admin.
- Product detail page displays description, price and stock.
- Cart displays selected products, quantities and total.
- Checkout creates an order and shows an order confirmation.
- Stock decreases after successful order placement.
- Registration and login allow customer accounts to be created and used.

## Conclusion
The project demonstrates the main workflow of a small e-commerce website using Django and SQLite. Real payment processing and shipping integration are future enhancements.
