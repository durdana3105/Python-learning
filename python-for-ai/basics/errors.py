# # Missing colon
# if x > 5  # SyntaxError
#     print("Big number")


# # Division by zero
# result = 10 / 0  # ZeroDivisionError

# # Variable doesn't exist
# print(score)  # NameError

# # Wrong type
# "hello" + 5  # TypeError

try:
    result = 10 / 0
except ZeroDivisionError:
    print("hello")
finally:
    print("iam always here to print")


# This fails if file doesn't exist
with open('missing.txt', 'r') as f:
    content = f.read()

# These cause ValueError
int("hello")        # Can't convert to number
int("12.5")         # int() doesn't accept decimals
list.remove("x")    # Item not in list


user = {"name": "Alice", "age": 25}
print(user["email"])  # KeyError - no email key


numbers = [1, 2, 3]
print(numbers[5])  # IndexError - only 3 items


# These cause TypeError
"hello" + 5            # Can't add string and number
len(42)                # Numbers don't have length
int([1, 2, 3])         # Can't convert list to int


text = "hello"
text.append("!")  # AttributeError - strings don't have append method