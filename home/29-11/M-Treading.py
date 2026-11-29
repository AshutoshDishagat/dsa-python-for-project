import threading
import time

orders = ["Order 1", "Order 2", "Order 3"]


# 1. Order Verification Thread
def verify_order():
    for order in orders:
        print(f"Verifying {order}...")
        time.sleep(1)


# 2. Payment Processing Thread
def process_payment():
    for order in orders:
        print(f"Processing payment for {order}...")
        time.sleep(1)


# 3. Inventory Update Thread
def update_inventory():
    for order in orders:
        print(f"Updating inventory for {order}...")
        time.sleep(1)


# Create three threads
t1 = threading.Thread(target=verify_order)
t2 = threading.Thread(target=process_payment)
t3 = threading.Thread(target=update_inventory)

# Start threads
t1.start()
t2.start()
t3.start()

# Wait for all threads to finish
t1.join()
t2.join()
t3.join()

print("All orders processed successfully!")