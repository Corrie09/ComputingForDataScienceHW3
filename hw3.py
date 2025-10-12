# 1)
# Create a function called "car_at_light"
# It should take one parameter: "light"
# which gives the color of a traffic light.
# If the color is "red", the function should return
# "stop". If the color is "green", the function
# should return "go". If the color is "yellow"
# the function should return "wait". If the color
# is anything else, the function should raise
# an exception with the following message:
# "Undefined instruction for color: <light>"
# where <light> is the value of the parameter light.
#
def car_at_light(light):
    if light == "red":
        return "stop"
    elif light == "green":
        return "go"
    elif light == "yellow":
        return "wait"
    else:
        raise ValueError(f"Undefined instruction for color: {light}")


# 2)
# Create a function named "safe_subtract" that
# takes two parameters and returns the result of
# the second value subtracted from the first.
# If the values cannot be subtracted due to its type,
# it returns None.
# If there is any other reason why it fails show the problem
#
def safe_substract(a, b):
    try:
        return a - b
    except TypeError:
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None


# 3)
# Imagine you have a dictionary with the attributes of a person
# {'name': 'John', 'last_name': 'Doe', 'birth': 1987}
# {'name': 'Janet', 'last_name': 'Bird', 'gender': 'female'}
# create two functions that returns the age of the person
# that handles both examples.
# Name the first function "retrieve_age_eafp" and follow EAFP
# Name the second function "retrieve_age_lbyl" and follow lbyl
#
from datetime import datetime


def retrieve_age_eafp(person_dict):
    try:
        birth_year = person_dict["birth"]
        current_year = datetime.now().year
        return current_year - birth_year
    except KeyError:
        print("Birth year not found for this person.")
        return None


def retrieve_age_lbyl(person_dict):
    if "birth" in person_dict:
        current_year = datetime.now().year
        return current_year - person_dict["birth"]
    else:
        print("Birth year not found for this person.")
        return None


# 4)
# Imagine you have a file named data.csv.
# Create a function called "read_data" that reads the file
# making sure to use to handle the fact
# that it might not exist.
#


def read_data():
    try:
        with open("data.csv", "r") as file:
            data = file.read()
            return data
    except FileNotFoundError:
        print("Error: 'data.csv' not found.")
        return None


# 5) Squash some bugs!
# Find the possible logical errors (bugs)
# in the code blocks below. Comment in each of them
# which logical errors did you find and correct them
### (a)
total_double_sum = 0
for elem in [10, 5, 2]:
    double = elem * 2
    total_double_sum += double  # bug: was += elem

# quick check:
assert total_double_sum == 34

### (b)
parts = []
for word in ["I", "am", "Groot"]:
    parts.append(word)  # bug: was string got overritten with word
string = " ".join(parts)  # bug: was missing join to create the string

# quick check:
assert string == "I am Groot"

### (c) Careful!
j = 10
# FIXED (count down from 10 to 1)
while j > 0:
    j -= 1  # bug: was j += 1

# quick check:
assert j == 0

### (d)
productory = 1  # bug: was initialized to 0
for elem in [1, 5, 25]:
    productory *= elem

# quick check:
assert productory == 125
