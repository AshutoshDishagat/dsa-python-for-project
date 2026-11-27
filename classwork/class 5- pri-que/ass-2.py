class Node:
    def __init__(self, patient_id, name, priority):
        self.patient_id = patient_id
        self.name = name
        self.priority = priority
        self.next = None

class HospitalPrQue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, patient_id, name, priority):

        new_node = Node(patient_id, name, priority)

        if self.front is None:
            self.front = self.rear = new_node
            print(f"\n[Success] Patient '{name}' added to the queue.")
            return

        if new_node.priority < self.front.priority:
            new_node.next = self.front
            self.front = new_node
            print(f"\n[Success] Patient '{name}' added to the queue.")
            return

        temp = self.front
        while temp.next is not None and temp.next.priority <= new_node.priority:
            temp = temp.next

        new_node.next = temp.next
        temp.next = new_node

        if new_node.next is None:
            self.rear = new_node
        print(f"\n[Success] Patient '{name}' added to the queue.")

    def display_next(self):
            
        if self.front is None:
            print("\n[Info] The queue is empty. No patients to display.")
            return
            
        print(f"\n[Next Patient] ID: {self.front.patient_id}, Name: {self.front.name}, Priority: {self.front.priority}")

    
    def dequeue(self):      

        if self.front is None:
            print("\n[Info] The queue is empty. No patients to remove.")
            return

        treated = self.front
        self.front = self.front.next
        if self.front is None:
            self.rear = None

        print(f"\n[Treated] Patient '{treated.name}' has been treated and removed from the queue.")



    def display_all(self):

        if self.front is None:
            print("\n[Info] No waiting patients.")
            return

        temp = self.front
        
        while temp:
            print(f"ID: {temp.patient_id}, Name: {temp.name}, Priority: {temp.priority}")
            print("---------------------------------------------")
            temp = temp.next


if __name__ == "__main__":
    hospital = HospitalPrQue()

    while True:
        print("\n--- Hospital Priority Queue Menu ---")
        print("1. Add Patient to Queue")
        print("2. Display Next Patient")
        print("3. Treat and Remove Patient from Queue")
        print("4. Display All Waiting Patients")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            patient_id = input("Enter Patient ID: ")
            name = input("Enter Patient Name: ")
            priority = int(input("Enter Priority (lower number = higher priority): "))
            hospital.enqueue(patient_id, name, priority)
        elif choice == '2':
            hospital.display_next()
        elif choice == '3':
            hospital.dequeue()
        elif choice == '4':
            hospital.display_all()
        elif choice == '5':
            print("Exiting the program.")
            break
        else:
            print("[Error] Invalid choice. Please try again.")
