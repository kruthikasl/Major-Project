import cv2
from pymongo  import MongoClient
from datetime import datetime

#CONNECT TO MONGODB
client = MongoClient("mongodb://localhost:27017")
db = client["inventory_db"]
products = db["products"]
transactions = db["transactions"]

#create QR detection
qr_detector = cv2.QRCodeDetector()

#open laptop camera
camera = cv2.VideoCapture(0)

print("Camera started...")
print("Show the QR code to the camera.")

# QR scan control
qr_already_detected = False

#counter for stable detection 
detected_count = 0
missing_count = 0

#number of frames required
DETECTION_THRESHOLD = 3
MISSING_THRESHOLD = 15


while True:

    #capture camera frame
    success, frame = camera.read()

    if not success:
        print("Cannot access camera.")
        break

    #detect and decode QR
    data, points, _ = qr_detector.detectAndDecode(frame)

    #if QR is dtected
    if data:

         #QR is currently visible
         detected_count += 1
         missing_count = 0

         # Accept QR only after stable detection
         if detected_count >= DETECTION_THRESHOLD:
             
            if not qr_already_detected:
            
                print("QR code Detected:", data)


                #find product in mongodb
                product = products.find_one({
                    "qr_id": data
                })
                if product:
                    name = product["name"]
                    quantity = product["quantity"]

                    print("Product Name:", name)
                    print("Stock Before:", quantity)

                    #Check stock
                    if quantity > 0:
                        new_quantity = quantity - 1

                        #update database
                        products.update_one(
                            {"qr_id": data},
                            {
                                "$set":{"quantity": new_quantity}   
                            }
                        
                        )

                        #save transaction
                        transactions.insert_one({
                            "qr_id": data,
                            "product": name,
                            "action": "DEDUCT",
                            "change": -1,
                            "previus_quantity": quantity,
                            "current_quantity": new_quantity,
                            "time": datetime.now() 
                        })

                        # Terminal output
                        print()
                        print("PRODUCT DEDUCTED")
                        print(f"{name} -> -1")
                        print()
                        print("Stock Remaining :", new_quantity)

                    else:
                        print()
                        print("OUT OF STOCK")
                        print(f"{name} -> 0 remaining")

                else:
                    print()
                    print("PRODUCT NOT FOUND")
                    print("QR ID:",data)

                print("............")



                #Lock this QR
                qr_already_detected = True
    else:
        #QR was not detected in this frame
        detected_count = 0
        missing_count += 1

        #only reset after QR has been missing
        #for several frames
        if missing_count >= MISSING_THRESHOLD:

             qr_already_detected = False

    #Show camera window
    cv2.imshow("QR Scanner", frame)

    #press Q to exit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break



#Release camera 
camera.release()
cv2.destroyAllWindows()
client.close()
