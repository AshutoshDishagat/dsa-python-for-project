class Account:

    def __init__(self,acc_no, balance):
        self.__balance = balance
        self.acc_no = acc_no

        self.lock = threading.Lock()

        Account.total_accounts += 1

    def print_receipt(self, tx_type, amount):
        tx_id = random.randint(1000, 9999)
        time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"Receipt [ID: {tx_id}] | {tx_type}: Rs.{amount} | Balance: Rs.{self.__balance} | Time: {time_now}")

    def get_balance(self):
        return self.__balance

    def set_balance(self,amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Negative")

    def  deposite(self,amount):
        with self.lock:
            self.__balance += amount
            self.print_receipt("Deposite", amount)


    def withdraw(self,amount):
        with self.lock:
            if amount > self.__balance:
                raise ValueError("Insufficient")
            self.__balance -= amount
            self.print_receipt("Withdrow", amount)

    @classmethod
    def get_total_accounts(cls):
        return cls.total_accounts        

class Customer:
    def __init__(self, name, account):
        self.name = name
        self.account = account

    def deposit(self, amount):
        self.account.deposit(amount)

    def withdraw(self, amount):
        try:
            self.account.withdraw(amount)
        except ValueError as e:
            print(f"Transaction Failed for {self.name}: {e}")    