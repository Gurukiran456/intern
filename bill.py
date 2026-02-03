total_bill_amount=float(input("enter the total bill amount:"))
number_of_people=int(input("enter the number of people:"))
bill_per_person=total_bill_amount/number_of_people
print(f"total bill is {total_bill_amount}, each person should pay: {bill_per_person}")
