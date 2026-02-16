# Weight conversion from kilograms to pounds
kg = float(input("Enter weight in kilograms: "))
pounds = kg * 2.2
print(f"The weight in pounds is: {pounds}")

# Credit card interest calculator
netBalance = float(input("Enter net balance: "))
payment = float(input("Enter payment made: "))
d1 = int(input("Enter number of days in billing cycle: "))
d2 = int(input("Enter number of days payment made before billing cycle: "))
interestRatePerMonth = float(input("Enter interest rate per month (e.g., 0.0152): "))

averageDailyBalance = (netBalance * d1 - payment * d2) / d1

interest = averageDailyBalance * interestRatePerMonth

print(f"The interest on unpaid balance is: ${interest:.2f}")


#distance between two cars

import math


x = float(input("Enter average speed of car A (mph) traveling west: "))
y = float(input("Enter average speed of car B (mph) traveling south: "))


hours = int(input("Enter elapsed time (hours): "))
minutes = int(input("Enter elapsed time (minutes): "))

total_time = hours + minutes / 60

# Calculate distances traveled
distance_A = x * total_time
distance_B = y * total_time


shortest_distance = math.sqrt(distance_A**2 + distance_B**2)

print(f"The shortest distance between the cars is: {shortest_distance:.2f} miles")
