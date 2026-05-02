# +——————————————————————————+
# |          Dice            |  <-- The Class Name
# +——————————————————————————+
# | - sides (integer)        |  <-- Attribute: How big is it?
# | - current_value (int)    |  <-- Attribute: What did we roll?
# +——————————————————————————+
# | + roll()                 |  <-- Method: Pick a random number
# | + show_dice()            |  <-- Method: Draw the dice face
# +——————————————————————————+

import random

class Dice:
	# instance method
	def __init__(self, sides):
		self.sides = sides
		self.current_value = 0

	def roll(self):
		self.current_value = random.randint (1, self.sides)
		return self.current_value

	def show_dice(self):
		edge = "+" + "—" * (len(str(self.sides)) + 2) + "+"
		len("16") # -> 2
		print(edge)
		print(f"| {self.current_value} |")
		print(edge)

# +———+ +———+
# | 6 | | 7 |
# +———+ +———+

class D20(Dice):
	def __init__(self):
		super().__init__(20)

class D4(Dice):
	def __init__(self):
		super().__init__(4)


if __name__ == "__main__":
	# 1. ask how many sides -> int
	sides = int(input("how many sides?"))
	# 2. create a dice with that many sides
	dice = Dice(sides)
	# 3. roll the dice
	dice.roll()
	# 4. show the dice face
	dice.show_dice()
