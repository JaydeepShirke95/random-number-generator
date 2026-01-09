import random

# using random() to generate a random number

print("A random number between 0 and 1 is : ", end="")
print(random.random())

# using seed() to seed a random number
random.seed(5)
print("The mapped random number with 5 is : ", end="")
print(random.random())

# using seed() to seed different random number
random.seed(7)


print("The mapped random number with 7 is : ", end="")
print(random.random())

# using seed() to seed to 5 again
random.seed(5)


print("The mapped random number with 5 is : ", end="")
print(random.random())


random.seed(7)


print("The mapped random number with 7 is : ", end="")
print(random.random())