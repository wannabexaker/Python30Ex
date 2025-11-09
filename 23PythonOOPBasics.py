# Objects are containers of logic pretending to be real things.
# Classes make that illusion reusable.

# --- Basic Class Example ---
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print(f"{self.name} barks politely.")

    def get_info(self):
        return f"{self.name} is {self.age} years old."

# Creating objects
dog1 = Dog("Rex", 5)
dog2 = Dog("Luna", 3)

print(dog1.get_info())
print(dog2.get_info())
dog1.bark()

# --- Inheritance Example ---
class GuideDog(Dog):
    def __init__(self, name, age, trained):
        super().__init__(name, age)
        self.trained = trained

    def bark(self):
        print(f"{self.name} barks only when necessary.")

    def guide(self):
        if self.trained:
            print(f"{self.name} calmly guides its owner.")
        else:
            print(f"{self.name} is still in training.")

gd = GuideDog("Milo", 4, True)
gd.bark()
gd.guide()

# --- Class variables and static methods ---
class Counter:
    count = 0

    def __init__(self):
        Counter.count += 1

    @staticmethod
    def report():
        print("Objects created so far:", Counter.count)

a = Counter()
b = Counter()
Counter.report()

# Polymorphism sneak peek
for dog in [dog1, gd]:
    dog.bark()
