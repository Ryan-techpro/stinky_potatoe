class Car:
    def __init__(self, model, color, honk_sound="honk honk"):
        self.model=model
        self.color=color
        self.__speed = 0
        self.honk_sound = honk_sound

    def __repr__(self):
        return f"its a {self.color} {self.model}! it's going at {self.__speed}km/h."

    def drive(self, target_speed=30):
        if target_speed < 0:
            print("you can't go negative speed dummy!")
        elif target_speed == 0:
            print("braking to a stop...")
            self.__speed = 0
        elif self.__speed < target_speed:
            print("speeding up...")
            self.__speed = target_speed
        elif self.__speed > target_speed:
            print("slowing down...")
            self.__speed = target_speed
        else:
            print("car is already at desired speed.")
    
    def brake(self):
        self.drive(target_speed=0)
    
    def honk(self):
        print(self.honk_sound)


my_bugatti = Car("bugatti", "rainbow")
my_lamborghini = Car("lamborghini", "cyan")
my_DONKEY = Car("cow", "albino", honk_sound="quack")
print(my_bugatti, my_lamborghini, my_DONKEY)
my_bugatti.drive(target_speed=999999999999999999999999999999999999999999999)
my_lamborghini.drive(target_speed=6767)
my_DONKEY.drive(target_speed=3)
print(my_bugatti, my_lamborghini, my_DONKEY)
my_bugatti.brake()
my_lamborghini.brake()
my_DONKEY.brake()
print(my_bugatti, my_lamborghini, my_DONKEY)
my_bugatti.honk()
my_lamborghini.honk()
my_DONKEY.honk()
