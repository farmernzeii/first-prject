while True:
    try:
        equation = input("Enter an equation (e.g., 2 + 2): ")
        result = eval(equation)
        print("The result is:", result)
    except Exception as e:
        print("Invalid input. Please enter a valid equation.")
    
    again = input("Do you want to calculate another equation? (yes/no): ").strip().lower()
    if again != 'yes':
        break
    