print("Welcome to the tip calculator!\n")
bill = float(input("What was the total bill?\n"))
tip= float(input("How much tip would you like to give? 10, 12, or 15\n"))/100 #tip as a percentage
num_of_people = int(input("How man people to split the bill?\n"))
amount_to_pay_each = ((bill*tip)+bill)/num_of_people
print(f"Each person should pay ${round(amount_to_pay_each, 2)}")