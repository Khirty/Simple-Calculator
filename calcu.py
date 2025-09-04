#    Working calculator

while True:
    num1 = float(input("Choose your 1st number: "))
    ope = input("Choose your Operations: ")
    num2 = float(input("Choose your 2nd number: "))

    if ope == "+":
        print('Your answer is: ', (num1 + num2))
        break
    elif ope == "-":
        print('Your answer is: ', (num1 - num2))
    elif ope == "*":
        print('Your answer is: ', (num1 * num2))
        break
    elif ope == "/":
        if num2 == 0 or num1 == 0 :
         print("Error! Cannot divide by zero.")
        else:
            print('Your answer is: ', (num1 / num2))
        break
