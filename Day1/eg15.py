#Dictionary in Python
#A dictionary is a collection of key-value pairs. 
#Each key is unique and maps to a specific value. 
#Dictionaries are mutable, meaning you can change their contents after creation.

countries = {}
print(countries)  # Output: {}
countries= dict()
print(countries)  # Output: {}

countries["India"] = "New Delhi"
countries["USA"] = "Washington D.C."
print(countries)  # Output: {'India': 'New Delhi', 'USA': '

for key, value in countries.items():
    print(key, ":", value)  

countries["India"] = "Delhi"  # Update the value for the key "India"
print(countries)  # Output: {'India': 'Delhi', 'USA': 'Washington

del countries["USA"]  # Remove the key-value pair for "USA"
print(countries)  # Output: {'India': 'Delhi'}