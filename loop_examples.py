# Python Loops Guide for Beginners

print("=" * 50)
print("TYPE 1: FOR LOOPS")
print("=" * 50)

# For loop with range() - repeats a set number of times
print("\n1. Basic for loop with range(5):")
for i in range(5):
    print(f"Count: {i}")  # Prints 0, 1, 2, 3, 4

print("\n2. For loop with range(1, 6) - start to end:")
for i in range(1, 6):
    print(f"Number: {i}")  # Prints 1, 2, 3, 4, 5

print("\n3. For loop with range(0, 10, 2) - with step size:")
for i in range(0, 10, 2):
    print(f"Even: {i}")  # Prints 0, 2, 4, 6, 8

# For loop with a list
print("\n4. For loop through a list:")
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(f"I like {fruit}")

# For loop with string
print("\n5. For loop through a string:")
word = "Hello"
for letter in word:
    print(letter)

print("\n" + "=" * 50)
print("TYPE 2: WHILE LOOPS")
print("=" * 50)

# While loop - repeats while condition is True
print("\n6. Basic while loop - countdown:")
count = 5
while count > 0:
    print(f"Countdown: {count}")
    count = count - 1  # Important: update the variable!
print("Blast off!")

print("\n7. While loop with user input:")
# Uncomment to try this one:
# answer = ""
# while answer != "yes":
#     answer = input("Do you want to continue? (yes/no): ").lower()
# print("Great! Let's continue.")

print("\n8. While loop with break:")
number = 0
while True:  # Infinite loop
    number += 1
    print(f"Number: {number}")
    if number >= 5:
        break  # Exit the loop
print("Loop ended!")

print("\n" + "=" * 50)
print("USEFUL LOOP PATTERNS")
print("=" * 50)

# Nested loops
print("\n9. Nested loops (loop inside a loop):")
for i in range(3):
    for j in range(3):
        print(f"({i}, {j})", end=" ")
    print()  # New line after each inner loop

# Loop with continue (skip iteration)
print("\n10. Loop with continue (skip even numbers):")
for i in range(10):
    if i % 2 == 0:  # If i is even
        continue  # Skip to next iteration
    print(f"Odd number: {i}")

# Loop with else
print("\n11. For loop with else:")
for i in range(5):
    print(i)
else:
    print("Loop finished!")

print("\n" + "=" * 50)
print("PRACTICAL EXAMPLES")
print("=" * 50)

# Example 1: Calculate sum of numbers
print("\n12. Calculate sum of numbers 1 to 10:")
total = 0
for num in range(1, 11):
    total += num
print(f"Sum: {total}")

# Example 2: Find maximum in a list
print("\n13. Find the largest number:")
numbers = [3, 7, 2, 9, 1, 5]
max_num = numbers[0]
for num in numbers:
    if num > max_num:
        max_num = num
print(f"Largest number: {max_num}")

# Example 3: Pattern printing
print("\n14. Print a pattern:")
for i in range(5):
    print("*" * (i + 1))

print("\n" + "=" * 50)
print("QUICK REFERENCE")
print("=" * 50)
print("""
FOR LOOPS:
  for item in sequence:
      # do something with item

  for i in range(10):      # 0 to 9
  for i in range(1, 11):   # 1 to 10
  for i in range(0, 10, 2): # 0, 2, 4, 6, 8

WHILE LOOPS:
  while condition:
      # do something
      # update condition (important!)

BREAK: Exit the loop immediately
CONTINUE: Skip to next iteration
ELSE: Runs when loop completes normally (not with break)
""")
