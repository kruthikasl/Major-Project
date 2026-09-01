# OpenCV-Based QR Inventory Management System

## Overview

This project is a prototype inventory management system that uses QR codes, OpenCV, Python, and MongoDB to automate product identification and stock deduction.

The system detects a QR code using a laptop camera, identifies the corresponding product from the MongoDB database, deducts one quantity from the available stock, and records the transaction details.

## Technologies Used

- Python
- OpenCV
- MongoDB
- MongoDB Compass
- PyMongo
- QR Code

## System Workflow

QR Code
↓
OpenCV Camera Detection
↓
QR ID Extraction
↓
MongoDB Product Search
↓
Product Identification
↓
Stock Deduction (-1)
↓
Transaction Recorded

## Features

- QR code generation for prototype products
- QR code detection using OpenCV
- Product identification using MongoDB
- Automatic stock deduction
- Transaction history storage
- Previous and current stock tracking
- Timestamped transactions

## Project Structure

```text
qr_inventory/
├── database/
│   ├── products.json
│   └── transactions.json
├── Apple.png
├── Banana.png
├── Mango.png
├── create_database.py
├── generate_qr.py
├── scan_qr.py
└── test_mongodb.py

## Current Prototype

The current prototype uses sample products such as Mango, Apple, and Banana. Each product is associated with a QR ID stored in MongoDB.

When a QR code is scanned using the laptop camera, OpenCV detects and decodes the QR code. The QR ID is then searched in MongoDB to identify the product.

If the product is found, one quantity is deducted from the available stock and the transaction is stored in the MongoDB `transactions` collection.

## Example Output

```text
QR Code Detected: MANGO001

Product Name: Mango
Stock Before: 50

PRODUCT DEDUCTED
Mango → -1

Stock Remaining: 49

## Web-Based Shopping Cart

A simple fruit shopping cart prototype developed using HTML, CSS, and JavaScript.

### Features

- Fruit product display
- Add to cart
- Quantity tracking
- Total item calculation
- Total price calculation
