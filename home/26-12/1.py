import threading
import time 
from datetime import datetime

class Room:
    def __init__(self, room_number, room_type, room_charge=0.0):
        
        self.room_number = room_number
        self.room_type = room_type

        self.__room_charge = 0.0

        self.room_charge = room_charge

        self.booking_date =None

    def room_charge(self,amount)    