# def greet():
#     print("hello")
#     print("welcome to python for ai")

# greet()

# def check_weather():
#     temp=int(input("enter the temperature: "))
#     if temp<30:
#         print("cold")
#     elif temp==30:
#         print("normal")
#     else:
#         print("hot")        
# check_weather()

# def greet(name,age=25):#the default value should not be followed by undefault value
#     print(f"hello {name}, you are {age} years old")      
# greet(name="alia")
# greet(78,"alia")





# discount=20
# def calculate_total(price, tax_rate, discount):
#     discount=10
#     tax = price * tax_rate
#     final_price = price + tax - discount
#     print(f"Total: ${final_price}")

# # Order matters!
# calculate_total(100, 0.08, 10) 
# discount # $98


def prints(a,b):
    #return a+b
    print(a+b)
result=prints(5,10)

# result+15

def calculate_area(width, height):
    area = width * height
    return area

# Store the returned value
room_area = calculate_area(10, 12)
print(f"Room size: {room_area} sq ft")  # Room size: 120 sq ft


def double(number):
    return number * 2

# Store in variable
result = double(5)

# Use in expressions
total = double(5) + double(3)  # 10 + 6 = 16

# Pass to other functions
print(double(10))  # 20

# Use in conditions
if double(7) > 10:
    print("Big number!")