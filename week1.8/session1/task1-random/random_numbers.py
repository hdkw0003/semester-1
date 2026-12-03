import random

# Get user to input how many random numbers they want

# Generate this many random numbers

# Write the random numbers to a file named random.txt, one number per line

randomamount = int(input("How many random numbers do you want? "))

seed = random.seed(randomamount)

with open("random.txt", "w") as file:
  while randomamount > 0:
    randomnumber = str(random.randint(1, 100))
    file.write("\n" + randomnumber)
    randomamount = randomamount - 1
    seed = random.seed(randomamount)
