import random

# Read names from a file

with open("names.txt") as infile:
    names = [ line.strip() for line in infile ]

# Ask user to enter a number, then randomly choose that many names
# from the list, avoiding any duplicate choices

amountofnames = int(input("Please enter the number of names you would like. "))

random.seed(9)

namelist = []
while amountofnames > 0:
    name = (random.choice(names))
    if name != namelist:
        print(name)
        namelist.append(name)
    else:
        continue
    amountofnames = amountofnames - 1
    

    


# Display the chosen names, one per line
