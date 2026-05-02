from abc import ABC, abstractmethod

class Animal(ABC):
	def __init__(self, name: str, legs: int):
		self.name = name
		self.legs = legs

	def __repr__(self):
		return f"{self.name} has {self.legs} legs."

	@abstractmethod
	def speak(self):
		raise NotImplementedError("Subclasses must implement this method.")

class FourLeggedAnimal(Animal):
	def __init__(self, name: str):
		super().__init__(name, legs=4)

class Dog(FourLeggedAnimal):
	def speak(self):
		print(f"{self.name} says woof woof!")

class Cow(FourLeggedAnimal):
	def speak(self):
		print(f"{self.name} says quack quack!")

class Sheep(FourLeggedAnimal):
	def speak(self):
		print(f"{self.name} says baa baa!")

class TwoLeggedAnimal(Animal):
	def __init__(self, name: str):
		super().__init__(name, legs=2)

class Chicken(TwoLeggedAnimal):
	def speak(self):
		print(f"{self.name} says cluck cluck!")

class Shrek(TwoLeggedAnimal):
	def speak(self):
		print(f"{self.name} says GET OUTTA MY SWAMP!")


# Inheritance: when a child class derives from a parent class
# Polymorphism: when different classes have methods with the same name but different implementations
# Abstraction: when a class defines methods that must be implemented by subclasses
# Encapsulation: when a class restricts access to its internal data and methods
# Decorator: a function that changes another function OR class. Starts with @
