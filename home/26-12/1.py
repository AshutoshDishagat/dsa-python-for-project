import threading
import time 
from datetime import datetime
import hotelutils

class Room:
    def __init__(self, room_no, room_type, charge):
        self.room_no = room_no
        self.room_type = room_type
        self.__charge = charge  # Private variable
        self.date = None

    def display(self):
        print(f"Room {self.room_no} ({self.room_type}) - Rs.{self.__charge}")

    def get_charge(self):
        return self.__charge

    def set_charge(self, amount):
        self.__charge = amount

    def total_bill(self,days):
        if days <= 0:
            raise ValueError("Days must be more than 0")
        return self.__charge * days

    def __add__(self, other):
        return self.__charge + other.__charge

class Hotel:
    def __init__(self):
        self.reservation = []

    def book(self, guest, room, days):
        try:
            bill = room.total_bill(days)
            room.date = datetime.now().date()

            self.reservation.append(f"{guest} - Room {room.room_no} - Rs.{bill} ({room.date})")
            print(f"Booked for {guest}: Rs.{bill}")
        except ValueError as e:
            print(f"Error for {guest}: {e}")

    def show_booking(self):
        print("\nAll Reservation")
        for r in self.reservation:
            print(r)

hotelutils.greet()


r1 = Room(101, "Deluxe", 2000)
r2 = Room(102, "Suite", 3000)
r1.display()

r1.set_charge(2500)
print("New Charge:", r1.get_charge())

print("Combined Charge:", r1 + r2)

hotel = Hotel()

t1 = threading.Thread(target=hotel.book, args=("Alice", r1, 2))
t2 = threading.Thread(target=hotel.book, args=("Bob", r2, 3))
t3 = threading.Thread(target=hotel.book, args=("Charlie", r1, -1))

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

hotel.show_booking()