users = {
    1111: {"Name": "Arti", "Account_number": 45, "phn.no": 9649942452, "balance": 45000},
    2222: {"Name": "Sneha", "Account_number": 56, "phn.no": 9588971988, "balance": 50000},
    3333: {"Name": "Neelam", "Account_number": 67, "phn.no": 8949887143, "balance": 60000},
    4444: {"Name": "Tanisha", "Account_number": 77, "phn.no": 8007897143, "balance": 80000},
    5555: {"Name":"Shivani", "Account_number": 87, "phn.no": 6378852452, "balance": 60000},
    6666: {"Name": "Neelam", "Account_number": 58, "phn.no": 8949819208, "balance": 78000}
}
user_pin = int(input("Enter Your Pin: "))
if user_pin in users:
    data = users[user_pin]
    print(f"\nWelcome {data['Name']}")
    while True:
        print("\n-- WELCOME TO ATM --")
        print("1. CHECK BALANCE")
        print("2. WITHDRAWAL")
        print("3. DEPOSIT")
        print("4. EXIT")
        choice = int(input("\nEnter your choice (1-4): "))
        if (choice==1):
            print("Your cureent balance is",data.get("balance"))
        elif(choice==2):
            amount=int(input("ENTER YOUR AMOUNT"))
            current_balance=int(data.get("balance"))
            if (amount>current_balance):
                print("You haven't This Much Amount In Your Account")
            else:
                total=current_balance-amount
                print("Now your Balance is",total)
        elif(choice==3):
            deposit=int(input("enter you amount"))
            total_balance=deposit+current_balance
            print("Now your balance is",total_balance)
        elif(choice==4):
            print("Thnks ..Visit again")
            break