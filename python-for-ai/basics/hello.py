# import requests

# # Download a web page
# response = requests.get("https://api.github.com")
# print(response.status_code)  # Should print 200

# print("Hello, World!")


power =  10**2
#print(power)  # Should print 100

person ={
    "name": "Alice",
    "age": 30,
    "city": "New York"
}
del person["age"]

person["name"]="alia"

person["area"]="jaipur"
person["age"]=30

#sets
my_set = [1, 2, 3, 5, 5]
unique_set = set(my_set)