import random

class Die:
    def __init__(self, sides=6):
        self.sides = sides

    def roll_die(self):
        print(random.randint(1, self.sides))

die6 = Die(6)
die10 = Die(10)
die20 = Die(20)

print ("6 sided die:")
for i in range(10):
    die6.roll_die()

print ("10 sided die:")
for i in range(10):
    die10.roll_die()

print ("20 sided die:")
for i in range(10):
    die20.roll_die()