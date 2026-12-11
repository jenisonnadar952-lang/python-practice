while True:
    print("Did you understand the whole lecture on while, for, range, continue, break, and pass?")
    stu = input("Enter 'yes' or 'no': ").lower()

    if stu == 'yes':
        print("Congratulations! You are the father of coding!")
        break
    elif stu == 'no':
        print("Moye Moye! You are a looser. Keep practicing!")
        break
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")