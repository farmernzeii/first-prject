# Random Number Picker
# A beginner-friendly guide to using random numbers in Python

import random

print("=" * 50)
print("RANDOM NUMBER PICKER")
print("=" * 50)

# METHOD 1: Random integer in a range
print("\n1. Pick a random number between 1 and 10:")
random_num = random.randint(1, 10)
print(f"Random number: {random_num}")

# METHOD 2: Pick a random number from a list
print("\n2. Pick a random number from a list:")
my_numbers = [5, 10, 15, 20, 25, 30]
picked = random.choice(my_numbers)
print(f"From {my_numbers}, picked: {picked}")

# METHOD 3: Random float between 0 and 1
print("\n3. Random float between 0 and 1:")
random_float = random.random()
print(f"Random float: {random_float}")

# METHOD 4: Random float in a range
print("\n4. Random float between 1.0 and 10.0:")
random_float_range = random.uniform(1.0, 10.0)
print(f"Random float: {random_float_range:.2f}")

# INTERACTIVE VERSION: Ask user for range
print("\n" + "=" * 50)
print("INTERACTIVE RANDOM PICKER")
print("=" * 50)

def random_picker():
    """Simple random number picker with user input"""
    print("\nEnter the range of numbers you want:")
    min_num = int(input("Minimum number: "))
    max_num = int(input("Maximum number: "))
    
    if min_num > max_num:
        print("Error: Minimum must be less than maximum!")
        return
    
    print(f"\nPicking a random number between {min_num} and {max_num}...")
    picked = random.randint(min_num, max_num)
    print(f"🎲 Random number: {picked}")

# Uncomment to run interactively:
# random_picker()

# MULTIPLE RANDOM NUMBERS
print("\n" + "=" * 50)
print("PICK MULTIPLE RANDOM NUMBERS")
print("=" * 50)

print("\n5. Pick 5 random numbers between 1 and 20:")
for i in range(5):
    num = random.randint(1, 20)
    print(f"  Number {i+1}: {num}")

print("\n6. Pick 3 random numbers from a list (no duplicates):")
my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
picked_list = random.sample(my_list, 3)
print(f"  Picked: {picked_list}")

# ADVANCED: Shuffle a list
print("\n7. Shuffle a list randomly:")
shuffle_list = [1, 2, 3, 4, 5]
print(f"  Original: {shuffle_list}")
random.shuffle(shuffle_list)
print(f"  Shuffled: {shuffle_list}")

# GAME EXAMPLE: Guess the random number
print("\n" + "=" * 50)
print("GUESS THE NUMBER GAME")
print("=" * 50)

def guess_the_number():
    """Simple guessing game"""
    secret = random.randint(1, 100)
    attempts = 0
    max_attempts = 7
    
    print("\nI'm thinking of a number between 1 and 100!")
    print(f"You have {max_attempts} attempts to guess it.")
    
    while attempts < max_attempts:
        guess = int(input(f"\nAttempt {attempts + 1}: Guess the number: "))
        attempts += 1
        
        if guess == secret:
            print(f"🎉 Congratulations! You guessed it in {attempts} attempts!")
            return
        elif guess < secret:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")
    
    print(f"\n😢 Game over! The number was {secret}")

# Uncomment to play:
# guess_the_number()

# QUICK REFERENCE
print("\n" + "=" * 50)
print("QUICK REFERENCE")
print("=" * 50)
print("""
IMPORT FIRST:
  import random

COMMON FUNCTIONS:
  random.randint(1, 10)      # Random integer from 1 to 10 (inclusive)
  random.choice([1,2,3])     # Pick one item from a list
  random.random()            # Random float from 0.0 to 1.0
  random.uniform(1.0, 10.0)  # Random float in a range
  random.sample(list, 3)     # Pick 3 items from list (no duplicates)
  random.shuffle(list)       # Shuffle a list randomly
""")
