correctPin = 1234
balance = 1000
active = False
choice = 0
 
while not active:
    pin = int(input("Enter Your Pin First:"))
        
    if pin == correctPin:
        print("Welcome!")
        active = True
    else:
        print("Wrong PIN")

while active:
    print("===SISTEM ATM===")
    print("1. CHECK BALANCE")
    print("2. DEPOSIT")
    print("3. WITHDRAW")
    print("4. EXIT")
    choice = int(input("Your Option: "))
    
    match (choice):
        case 1:
            print(f"Your Blance is: {balance}")
        case 2:
            deposit = float(input("Enter Your Deposit Amount: "))
            
            if(deposit > 0):
                balance += deposit
                print(f"You have deposit RM {deposit} to your account!")
                print(f"Your total is {balance}")
            else:
                print("INVALID AMOUNT")
        case 3:
            withdraw = float(input("Enter Your Withdraw Amount: "))
            
            if withdraw > balance:
                print(f"You only have RM {balance}")
            else:
                balance -= withdraw
                
                print(f"Your Balance is RM {balance}")
        case 4:
            print("Bye Bye!")
            active = False

