class Node:
    def __init__(self, patient_id, name, priority):
        self.patient_id = patient_id
        self.name = name
        self.priority = priority
        self.next = None

class HospitalPriorityQueue:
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
            
        print("\n--- All Waiting Patients (Priority Order) ---")
        temp = self.front
        while temp is not None:
            priority_label = {1: "Critical", 2: "Serious", 3: "Normal"}.get(temp.priority, "Unknown")
            print(f"ID: {temp.patient_id} | Name: {temp.name} | Priority: {temp.priority} ({priority_label})")
            temp = temp.next
        print("---------------------------------------------")



if __name__ == "__main__":
    hospital = HospitalPriorityQueue()

    while True:
        print("\n=== Hospital Emergency Management ===")
        print("1. Add Patient (enqueue)")
        print("2. Display next patient (display_next)")
        print("3. Remove patient after treatment (dequeue)")
        print("4. Display all waiting patients (display_all)")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            p_id = input("Enter Patient ID: ")
            name = input("Enter Patient Name: ")
            try:
                priority = int(input("Enter Priority (1=Critical, 2=Serious, 3=Normal): "))
                if priority not in [1, 2, 3]:
                    print("Invalid priority! Please enter 1, 2, or 3.")
                else:
                    hospital.enqueue(p_id, name, priority)
            except ValueError:
                print("Invalid input! Priority must be a number.")
                
        elif choice == '2':
            hospital.display_next()
            
        elif choice == '3':
            hospital.dequeue()
            
        elif choice == '4':
            hospital.display_all()
            
        elif choice == '5':
            print("Exiting program...")
            break
            
        else:
            print("Invalid choice! Please select a number between 1 and 5.")