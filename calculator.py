def add(p,q):
    return p + q
def subtract(p,q):
    return p - q
def multiply(p,q):
    return p * q        
def divide(p,q):
    if q == 0:
        return "Cannot divide by zero"
    return p / q    
def calculator():
    print("Welcome to the calculator!")
    print("Choose an operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    
    choice = input("Enter choice (1/2/3/4): ")
    
    if choice in ['1', '2', '3', '4']:
        p = float(input("Enter first number: "))
        q = float(input("Enter second number: "))
        
        if choice == '1':
            print(f"The result is: {add(p, q)}")
        elif choice == '2':
            print(f"The result is: {subtract(p, q)}")
        elif choice == '3':
            print(f"The result is: {multiply(p, q)}")
        elif choice == '4':
            print(f"The result is: {divide(p, q)}")
    else:
        print("Invalid choice. Please try again.")
