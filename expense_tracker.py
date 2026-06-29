#Expense Tracker Project

expenses=[] #list of expenses in the form of dictionary.
print("Welcome to Expense Tracker!")

while True:
    print("=====Menu====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Spending")
    print("4. Exit")
    
    choice=int(input("Please Enter Your Choice: "))
#add expense
    if choice==1:
        Date=input("Enter the Date:")
        Category=input("Enter the Category(like Food, Travel, Stationary, clothes,etc) : ")
        Description=input("Description: ")
        Amount=float(input("Enter The Amount: "))
        
        expense={
            "Date":Date,
            "Category":Category,
            "Description":Description,
            "Amount":Amount,
        }
        expenses.append(expense)
        print("\n Expense is added Successfully.")
        
#2. view all expenses
    elif choice==2:
        if(len(expenses)==0):
            print("No Expense Added")
        else:
            print("====This is Your Expense====")
            count=1
            for eachexpense in expenses:
                print(f"Expense Number {count} -> {eachexpense["Date"]}, {eachexpense["Category"]}, {eachexpense["Description"]}, {eachexpense["Amount"]}")
                count+=1
                
 # 3. view total spending
    elif choice==3:
        total=0
        for eachexpense in expenses:
            total = total + eachexpense["Amount"]
            
            print("\n TOTAL SPENDING= ", total)     
          
 # 4. Exit
    elif choice==4:
        print("Thankyou for using Expense Tracker!")
        break
    else:
        print("INVALID CHOICE. TRY AGAIN")
                             
            
        