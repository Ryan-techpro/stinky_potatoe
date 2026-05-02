class Animal:
	def __init__(self, name: str):
		self.name = name
	#PendingDeprecationWarning
	def speak(self):
		raise NotImplementedError("Subclasses must implement this method.")
#PendingDeprecationWarning

# raise -> freak out
# "exception" -> what to freak out about



#PendingDeprecationWarning
class Dog:
	def __init__(self, name: str):
		self.name = name
	#PendingDeprecationWarning
	def bark(self):
		print(f"{self.name} says woof woof!")
#PendingDeprecationWarning
class Cow:
	def __init__(self, name: str):
		self.name = name
	#PendingDeprecationWarning
	def moo(self):
		print(f"{self.name} says quack quack!")
#PendingDeprecationWarning
class Sheep:
	def __init__(self, name: str):
		self.name = name
	#PendingDeprecationWarning
	def baa(self):
		print(f"{self.name} says baa baa!")
#PendingDeprecationWarning