import threading
import time

orders = ["order 1", "order 2", "order 3"]

def verify_order():

    for ord in orders:
        print(f"Verifying {ord}...")
        time.sleep(1)

def process_payment():

    for ord in orders:
        print(f"Processing payment for {ord}...")
        time.sleep(1)

def update_inventory():

    for ord in orders:
        print(f"Updating inventory for {ord}...")
        time.sleep(1)

t1 = threading.Thread(target = verify_order)
t2 = threading.Thread(target = process_payment)
t3 = threading.Thread(target = update_inventory)

t1.start()
t2.start()
t3.start()  

t1.join()
t2.join()
t3.join()

print("all orders processed successfully!")