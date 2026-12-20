# Arithmetic Operations Using Multiple Inheritance

class Calculation1:
    def Summation(self, a, b):
        return a + b

class Calculation2:
    def Subtraction(self, a, b):
        return a - b

class Derived(Calculation1, Calculation2):
    def Division(self, a, b):
        if b == 0:
            return "Cannot divide by zero"
        return a / b

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

calc = Derived()
print("Addition:", calc.Summation(num1, num2))
print("Subtraction:", calc.Subtraction(num1, num2))
print("Division:", calc.Division(num1, num2))
