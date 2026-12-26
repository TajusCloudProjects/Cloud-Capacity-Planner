import math

users = int(input("How many users? "))
capacity = int(input("How many users per server? "))

if users > 0 and capacity > 0:
    servers = math.ceil(users / (capacity * 0.8))
    print("Servers needed:", servers)
    spare = (servers * capacity) - users
    print("Spare capacity:", spare)
else:
    print("Please enter positive numbers.")