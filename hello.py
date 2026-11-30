# # import requests

# # # Download a web page
# # response = requests.get("https://api.github.com")
# # # print(response.status_code)  # Should print 200

# # age = 17
# # has_lisence = True
# # # drunk = False
# # if age>=18 and  has_lisence:
# #     print('you can  drive')
# # else:
# #     print("you can't drive")

# # name = "i am bargav avvaru avvaru"
# # # greetings = f"hi my name is {name}"
# # # print(greetings)
# # print("i"  in name)
# # print(name.startswith('i'))
# # print(name.endswith('avvaru'))
# # print(name.count('avvaru'))

# # new_name=name.replace('avvaru','praneeth', 1)
# # print(new_name)


# # has_tickets = True
# # age = 17
# # # if has_tickets: #true #false
# # #     if age>=18: #true #false
# # #         print ("enjoy  your movie")
# # #     else:
# # #         print ("need supervison")
# # # else:
# # #         print ("please buy ticket")

# # if has_tickets and age>=18: 
# #        print ("enjoy  your movie")
# # elif not has_tickets and age>=18: 
# #        print ("please buy tickets")
# # elif has_tickets and age<=18: 
# #        print ("need supervison")
# # else:
# #        print ("N/L")


# # for  i in range(10):
# #     print('i love you')



# # def my_range(stop):    
# #     i = 0

# #     while i < stop:
# #         print('i love you')
# #         i += 1
       
# # my_range(10)


# # age =25
# # name ="praneeth"
# # my_list = [age, name , 5,8,9]

# # new_list = my_list[0] 

# # print(new_list) # age
# # my_list[0] = "pranmeetj"
# # print(my_list)
# # my_list.append('praneeth')
# # print(my_list)
# # my_list.remove('praneeth')
# # print(my_list)
# # my_list.insert(1,'praneeth')
# # print(my_list)

# # person = {     #dict
# #     "name": "praneeth",
# #     "age": 25,
# #     "city": "NY"    
# # }

# # del person["age"] 
# # person["name"] = "phdhhdh"
# # person["name1"] = "phdhhdsssh"

# # print(person)

# # if "name" in person:
# #     print(f"found {person["name"]}")
# # else:
# #     print('not found')



# #tuple

# # Empty tuple
# # empty = ()

# # # Tuple with items
# # point = (3, 5)
# # colors = ("red", "green", "blue")

# # # Single item tuple needs comma!
# # single = (42,)  # Note the comma
# # not_tuple = (42)  # This is just 42 in parentheses

# # # Without parentheses (implicit)
# # coordinates = 10, 20

# point = (3, 5)
# point1 = (4,7,8)

# # Get items
# print(point[0])
# print(point1[1])
#       # 3
# # print(colors[-1])    # "blue"

# # Slicing works too
# # print(colors[0:2])  # ("red", "green")


# # import datetime

# # today = datetime.datetime.now().today()
# # print(today)

# import pandas as pd
# import numpy as np

# # Create a NumPy array
# numbers = np.array([10, 20, 30, 40, 50])

# # Print the array
# print(numbers)

# # Basic operations
# print("Sum:", np.sum(numbers))
# print("Mean:", np.mean(numbers))
# print("Maximum:", np.max(numbers))
# print("Minimum:", np.min(numbers))

# data = {
#     "Name": ["Praneeth", "Bargav", "Rahul"],
#     "Age": [25, 24, 26]
# }

# df = pd.DataFrame(data)

# df.to_csv('data.csv')
# print(df)



# empty_set = set()  # NOT {} - that's a dict!

# # Set with values - both ways work
# numbers = {1, 2, 3, 4, 5}
# fruits = set(["apple", "banana", "orange"])

# # From a list (removes duplicates)
# scores = [85, 90, 85, 92, 90]
# unique_scores = set(scores)  # {85, 90, 92}
# colors = {"red", "blue"}

# # # Add items
# # colors.add("green")
# # print(colors)  # {'red', 'blue', 'green'}

# # # Remove items
# # colors.remove("blue")    # Error if not found
# # print(colors)  # {'red', 'blue', 'green'}
# # colors.discard("yellow") # No error if not found
# # print(colors)  # {'red', 'blue', 'green'}



# def add_amounts(current_total, amount):
#     return current_total + amount 


# retun_value = add_amounts(1, 3)

# new_sum = 3 + retun_value
# print(new_sum)

import requests
#mksdnkdkldmnk
#test
def temperature(latitude, longitude):

# Build the API URL with our parameters
 url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
 response = requests.get(url)
 data = response.json()
 return data["current"]["temperature_2m"]

temperature=temperature(48.85, 2.355)

print(temperature)

