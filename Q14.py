# Assignment 1 - Question 14

principal = float(input("Enter principal: "))
rate = float(input("Enter rate (%): "))
time = float(input("Enter time in years: "))
si = principal * rate * time / 100
print("Simple interest:", si)
print("Total amount:", principal + si)
