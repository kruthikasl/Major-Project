import qrcode

#Product OR IDs
products = {
    "Mango": "MANGO001",
    "Apple": "APPLE001",
    "Banana": "BANANA001"
}
for name, qr_id in products.items():
    qr = qrcode.make(qr_id)
    filename = f"{name}.png"
    qr.save(filename)
    print(f"QR created for {name}")
    