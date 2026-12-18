# class Dog(object):
class Dog:
    legs = 4
    tail = True

    def say(self):
        print("Woof!")

    def go(self):
        for i in self.legs:
            print(f'{i} legs')

dog_1 = Dog()
dog_1.say()
print(f"{dog_1.legs} legs")

dog_2 = Dog()
dog_2.legs
print(f"{dog_1.legs} legs")
