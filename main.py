import bank

def main():
    conto = bank.BankAccount.load_state("account.json", "Salvatore", "Petrolo", 1000)
    print(conto)

    while True:
        match bank.menu():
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
            case _:  # Default
                break

if __name__ == "__main__":
    main()