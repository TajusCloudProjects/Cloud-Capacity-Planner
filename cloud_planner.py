import math

users = int(input("How many users? "))
capacity = int(input("How many users per server? "))

if users <= 0 or capacity <=0:
     print("Please enter positive numbers.")
else:
     target_capacity = math.ceil(users * 1.20)
     servers = math.ceil(target_capacity / capacity)
     spare = (servers * capacity) - users

     print("Servers needed:", servers)
     print("Spare capacity:", spare)
     print("Extra capacity target: 20%")
