from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017")

# Create/select our database
db = client["inventory_db"]

# Create/select products collection
products = db["products"]

# Add our prototype products
products.insert_many([
    {
        "qr_id": "MANGO001",
        "name": "Mango",
        "quantity": 50
    },
    {
        "qr_id": "APPLE001",
        "name": "Apple",
        "quantity": 30
    },
    {
        "qr_id": "BANANA001",
        "name": "Banana",
        "quantity": 40
    }
])

print(" Database created successfully!")
print(" Products added successfully!")

client.close()