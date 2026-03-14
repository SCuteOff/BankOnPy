import time

class History:
    def __init__(self, type, amount, balance, timestamp=None):
        self.type = type
        self.amount = amount
        self.balance = balance
        self.timestamp = time.asctime()
        
    def __str__(self):
        return f"{self.type}{self.amount}, balance: {self.balance}, {self.timestamp}"

class BankAccount:
    def __init__(self, name, surname, balance=0, history=None): # se creo la lista nel parametro tutti gli oggetti la condivideranno
        self.name = name
        self.surname = surname
        self.balance = balance
        self.history = history if history is not None else [] # se history è diversa da None allora copia il suo valore altrimenti salva []

    def add_operation(self, type, amount):
        opr = History(type, amount, self.balance)
        self.history.append(opr)
    
    def viewBalance(self):
        print("Nel conto ci sono", self.balance, "€")

    def deposit(self):
        amount = int(input("Quanto vuoi depositare? "))

        self.balance += amount
        self.add_operation("+", amount)

    def withdraw(self):
        amount = int(input("Quanto vuoi prelevare? "))

        if(amount > self.balance):
            print("Non hai abbastanza soldi sul conto")
        else:    
            self.balance -= amount
            self.add_operation("-", amount)

    def __str__(self):
        return f"{self.name}, {self.surname}, {self.balance}, History: {[str(h) for h in self.history]}"

def menu() -> int:
    print("\t\t*******************************")
    print("\t\t* 1. Visualizza tutte le info *")
    print("\t\t* 2. Visualizza bilancio      *")
    print("\t\t* 3. Deposito                 *")
    print("\t\t* 4. Prelievo                 *")
    print("\t\t*******************************")
    return int(input("Cosa vuoi fare? "))


conto = BankAccount("Salvatore", "Petrolo", 1000)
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
