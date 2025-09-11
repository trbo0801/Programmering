print("välj nummer")
number_1 = input()
number_2 = input()
number_1 = int(number_1)
number_2 = int(number_2)



def addition(x, y):
    return x + y

def subtraction(x, y):
    return x - y 

def multiplication(x, y):
    return x * y 

def division(x, y):
    return x / y 

print("säg ett till nummer")
print("vad vill du göra?")
print("1, addition")
print("2, subtraction")
print("3, multiplication")
print("4, division")

choice = input()

if choice == "1" or choice == "addition":
    result_1 = addition(number_1, number_2)
    print("då blir svaret", result_1)

elif choice == "2" or choice == "subtraction":
    result_2 = subtraction(number_1, number_2)
    print("då blir svaret", result_2)

elif choice == "3" or choice == "multiplication":
    result_3 = multiplication(number_1, number_2)
    print("då blir svaret", result_3)

elif choice == "4" or choice == "division":
    result_4 = division(number_1, number_2)
    print("då blir svaret", result_4)

result_1 = addition(number_1, number_2)
result_2 = subtraction(number_1, number_2)
result_3 = multiplication(number_1, number_2)
result_4 = division(number_1, number_2)
