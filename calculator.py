print("A simple Calculator")
n1=float(input("Enter the first number: "))
n2=float(input("Enter the second number: "))
print("Select the operation")
print("1.Addition")
print("2.Subraction")
print("3.Multiplication")
print("4.Division")
print("5.Exit")
while True:
    choice=int(input("Enter Choice: "))
    if choice==1:
        print("Addition result = ",n1+n2)
    elif choice==2:
        print("Subraction result = ",n1-n2)
    elif choice ==3:
        print("Multiplication result = ",n1*n2)
    elif choice==4:
        if n2 !=0:
            print("Divison result = ",n1/n2)
        else:
            print("Cannot divide by zero")
    elif choice==5:
        print("Calculation Completed")
        break

    
