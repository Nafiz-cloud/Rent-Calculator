'''
Input from user
Total rent
Total food cost
Electricity units spent
Charge per unit of electricity
Persons sharing the flat

'''

'''
Output
Total amount to be paid by each person

'''

rent = int(input("Enter total rent: "))
food =  int(input("Enter total food cost: "))
electricity_units = int(input("Enter electricity units spent: "))
charge_per_unit = int(input("Enter charge per unit of electricity: "))
persons = int(input("Enter number of persons sharing the flat: "))

total_electricity_cost = electricity_units * charge_per_unit
total_cost = rent + food + total_electricity_cost
amount_per_person = total_cost / persons

print(f"Total amount to be paid by each person: {amount_per_person}")