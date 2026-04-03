# while True:
Num1 = int(input("enter the 1 no :"))
Num2 = int(input("enter the 2 no :"))
cal = int(
    input(
        """ Choose Any Method :
                1. Add
                2.Subtraction
                3.Multiplication
                4.Division : """
    )
)
if cal == 1:
    print("the ans", Num1 + Num2)
elif cal == 2:
    print("the ans", Num1 - Num2)
elif cal == 3:
    print("the ans", Num1 * Num2)
elif cal == 4:
    print("the and", Num1 / Num2)
