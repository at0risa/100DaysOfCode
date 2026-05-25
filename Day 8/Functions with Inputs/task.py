# def greet():
#     print("Hello Ebba")
#     print("How do you do Jack Bauer?")
#     print("Isn`t the weather nice?")
# greet()

# Functions that allows for inputs

# def greet_with_name(name):
#     print(f"Hello {name}")
#     print(f"How do you do {name}?")
#
# greet_with_name("Ebba")

# Functions with more than 1 input
def greet_with(name, location):
    print(f"Hello, {name}! What is it like in {location}?")
greet_with(name = "Ebba", location = "Madrid")
greet_with(location = "Madrid", name = "Ebba")

