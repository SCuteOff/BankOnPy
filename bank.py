import time
import json

class History:
    def __init__(self, type, amount, balance, timestamp=None):
        self.type = type
        self.amount = amount
        self.balance = balance
        self.timestamp = timestamp if timestamp is not None else time.asctime()

    def to_dict(self): # Operation info
        return {
            "type": self.type,
            "amount": self.amount,
            "balance": self.balance,
            "timestamp": self.timestamp,
        }

    @staticmethod
    def from_dict(data): # trasform dict to History object
        return History(data["type"], data["amount"], data["balance"], data.get("timestamp"))

    def __str__(self):
        return f"{self.type}{self.amount}, balance: {self.balance}, {self.timestamp}"

class BankAccount:
    def __init__(self, name, surname, balance=0, history=None): # initialize object
        self.name = name
        self.surname = surname
        self.balance = balance
        self.history = history if history is not None else []

    def add_operation(self, type, amount):
        opr = History(type, amount, self.balance)
        self.history.append(opr)
        self.save_state() # add operation to JSON
    
    def viewBalance(self):
        print("Nel conto ci sono", self.balance, "€")

    def deposit(self):
        try:
            amount = int(input("Quanto vuoi depositare? "))
        except ValueError:
            print("Errore: Non hai inserito un numero valido")
            print("\n")
            return

        self.balance += amount
        self.add_operation("+", amount)

    def withdraw(self):
        try:
            amount = int(input("Quanto vuoi prelevare? "))
        except ValueError:
            print("Errore: Non hai inserito un numero valido")
            print("\n")
            return

        if(amount > self.balance):
            print("Non hai abbastanza soldi sul conto\n")
        else:    
            self.balance -= amount
            self.add_operation("-", amount)

    def to_dict(self): # Bank account info
        return {
            "name": self.name,
            "surname": self.surname,
            "balance": self.balance,
            "history": [h.to_dict() for h in self.history],
        }

    def save_state(self, path="account.json"): # save bank account to JSON
        with open(path, "w", encoding="utf-8") as fp:
            json.dump(self.to_dict(), fp, ensure_ascii=False, indent=2)

    @classmethod
    def load_state(cls, path="account.json", default_name="", default_surname="", default_balance=0):
        try:
            with open(path, "r", encoding="utf-8") as fp:
                data = json.load(fp) # load bank account information from JSON
            history = [History.from_dict(h) for h in data.get("history", [])]
            return cls(data["name"], data["surname"], data["balance"], history)
        except (FileNotFoundError, json.JSONDecodeError): # if FileNotFound or Error on JSON
            return cls(default_name, default_surname, default_balance)

    def __str__(self):
        return f"{self.name}, {self.surname}, {self.balance}, History: {[str(h) for h in self.history[-2:]]}" # print only last 2 operation

def menu() -> int:
    print("\t\t*******************************")
    print("\t\t* 1. Visualizza tutte le info *")
    print("\t\t* 2. Visualizza bilancio      *")
    print("\t\t* 3. Deposito                 *")
    print("\t\t* 4. Prelievo                 *")
    print("\t\t*******************************")
    try:
        return int(input("Cosa vuoi fare? "))
    except ValueError:
            print("Errore: Non hai inserito un numero valido")


conto = BankAccount.load_state("account.json", "Salvatore", "Petrolo", 1000)

print(conto)

while(1):
    match menu():
        case 1:
            print(conto)
        case 2:
            conto.viewBalance()
        case 3:
            conto.deposit()
            conto.viewBalance()
        case 4:
            conto.withdraw()
            conto.viewBalance()
        case _: #Default
            break
