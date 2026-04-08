# Number_Collector

# Numbers only
try:
    number_1 = int(input("Enter number 1: "))
except ValueError:
    print("Not a valid number. Using 0 instead.")
    number_1 = 0
try:
    number_2 = int(input("Enter number 2: "))
except ValueError:
    print("Not a valid number. Using 0 instead.")
    number_2= 0
try:
    number_3 = int(input("Enter number 3: "))
except ValueError:
    print("Not a valid number. Using 0 instead.")
    number_3 = 0

print(f"Your number: {number_1}, {number_2}, {number_3}")

sum = number_1 + number_2 + number_3

average = sum / 3



print(f"Sum: {sum}")

print(f"Average: {average}")


      
