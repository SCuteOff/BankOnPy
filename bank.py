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

def viewBalance(conto):
    print("Nel conto ci sono", conto.balance, "€")

def deposit(conto):
    amount = int(input("Quanto vuoi depositare? "))

    conto.balance += amount
    conto.add_operation("+", amount)

def withdraw(conto):
    amount = int(input("Quanto vuoi prelevare? "))

    if(amount > conto.balance):
        print("Non hai abbastanza soldi sul conto")
    else:    
        conto.balance -= amount
        conto.add_operation("-", amount)
        


conto = BankAccount("Salvatore", "Petrolo", 1000)
print(conto)

while(1):
    match menu():
        case 1:
            print(conto)
        case 2:
            viewBalance(conto)
        case 3:
            deposit(conto)
            viewBalance(conto)
        case 4:
            withdraw(conto)
            viewBalance(conto)
        case _: #Default
            break
