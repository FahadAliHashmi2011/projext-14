class Dog:

    species = "dog"

    def __init__(self, name, breed):
        
        self.name = name
        self.breed = breed
        self.age = 0 


charlie = Dog("Charlie", "Golden Retriever")
max_dog = Dog("Max", "German Shepherd")

max_dog.age = 5


print(f"{charlie.name} is a {charlie.species}.")
print(f"{max_dog.name} is also a {max_dog.species}.")


print(f"Charlie is a {charlie.breed} and is {charlie.age} years old.")
print(f"Max is a {max_dog.breed} and is {max_dog.age} years old.")


