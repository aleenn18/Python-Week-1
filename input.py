name = input("Enter your name:")
print(f"Hi {name}")

num = int(input("Enter a number:"))
sum = num + 10
print(f"The sum is {sum}")

age = int(input("Enter your age:"))
print(f"You are {age} years old")


name = input("Enter your name: ")
print(f"Salam {name}")


name = input("Enter your name: ")
print("Hi"+ str(name)) #By string concatenation
print(f"Hi {name}")   #By f-string formatting

total = float(input("Enter a number: "))
sum = total + 1
print(f"The sum is {sum} ")

#Example 1
item_price = 12
quantity = int(input("How many items do you want? "))
# Backstage multiplication math
total_cost = item_price * quantity
print(f"Your total bill comes to: ${total_cost}")


#Example 2
total_cupcakes = 7
box_capacity = 2

# How many full boxes can we fill completely?
full_boxes = total_cupcakes // box_capacity  

# How many individual cupcakes are left over on the counter?
leftovers = total_cupcakes % box_capacity    

print(f"We packed {full_boxes} whole boxes.")
print(f"We have {leftovers} leftover cupcake(s) for ourselves! 🧁")























