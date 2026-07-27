
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
WHITE = "\033[97m"
RESET = "\033[0m"
print(BLUE+"="*50+RESET)
print(GREEN+"                 EXPENSE TRACKER       "+RESET)
print(BLUE+"="*50+RESET)
expenses=[]
while True:
    print(YELLOW+"  1: Add Expense"+RESET)
    print(YELLOW+"  2:View Expenses"+RESET)
    print(YELLOW+"  3:Search Expense "+RESET)
    print(YELLOW+"  4:Update Expense "+RESET)
    print(YELLOW+"  5:Delete Expense"+RESET)
    print(YELLOW+"  6:Total"+RESET)
    print(YELLOW+"  7:Exit"+RESET)
    choice=input("Enter your choice:")
    
    if choice=="1":
        print( CYAN+"  Add expense"+RESET)
        category=input(MAGENTA+"  Enter category:"+RESET)
        amount=float(input(MAGENTA+"  Enter amount:"+RESET))
        date=input(MAGENTA+"  Enter date:"  +RESET)
        expense={
            "category":category,
            "amount":amount,
            "date":date
        }
        expenses.append(expense)
        
        print(BLUE+"   Expenses add succussfully  "+RESET)
    elif choice=="2":
        print(CYAN+"   View expenses:"+RESET)
        if len(expenses)==0:
            print(RED +"  no expense found"+RESET)
        else:
            print(CYAN+"   expenses list:"+ RESET)
            count=1
            for expense in  expenses:
                 print(f"\nExpense {count}")
                 print("category",expense["category"])
                 print("amount",expense["amount"])
                 print("date",expense["date"])
                 
                 count=count+1
    elif choice=="3":
        search=input(CYAN+"   Enter category to search:"+RESET)
        found=False
        for expense in expenses:
            if expense["category"].lower()==search.lower():
                print("expence found:")
                print("category",expense["category"])
                print("amount",expense["amount"])
                print("date",expense["date"])
                found=True
                break
        if found==False:
          print(RED+"   expense not found:"+RESET)
    elif choice=="4":
        search=input(CYAN+"  Enter category to update:" +RESET)
        found=False
        for expense in expenses:
            if expense["category"].lower()==search.lower():
                newamount=input("enter new amount:")
                expense["amount"]=newamount
                print(GREEN+"expense update succussfully:"+RESET)
                found=True
                break
        if found==False:
            print(RED+ "  expenses not found:"+RESET)   
    elif choice=="5":
        search=input(CYAN+"Enter category to delete:"+RESET)
        found=False
        for expense in expenses:
            if expense["category"].lower()==search.lower():
                expenses.remove(expense)
                print(GREEN+"   expense delete succussfully:"+RESET)
                found=True
                break
        if found==False:
            print(RED+"    expenses not found:"+RESET)  
    elif choice=="6":
        total=0
        for expence in expenses:
            total=total+expence["amount"]
            print(BLUE + f"\nTotal Expense = {total}" + RESET)
    elif choice=="7":
         print(GREEN + "\nThank you for using Expense Tracker!" + RESET)
         break
    else:
        print(RED + "Invalid choice! Please try again." + RESET)
         

        
                 
                