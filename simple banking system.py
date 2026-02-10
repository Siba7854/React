#write a program to create simple bnaking system
bank={}
while True:
    print("1. Deposit")
    print("2. Withdrow")
    print("3. Check Balance")
    print("4. Exit")
    opt=input("Chose your option")
    match(opt):
        case 1:
            account=int(input("Enter your account number"))
            if account not in bank:
                dip=int(input("Enter your amount"))
                
    
