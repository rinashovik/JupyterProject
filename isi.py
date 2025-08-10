print("\n********* List ********\n")

data_list = []
print(data_list)
data_list.append("apple")
data_list.append("Orange")

print(data_list)
data_list.insert(2, {"1":"pc","2":"java"})
print(type(data_list))
print(data_list)
print(data_list[2]["1"])

data = [4,5,8,9,7,66,27,41,5,7,7]
letters = ["p","a","b", "d"]
print(data.count(7))
#print(data.copy())
 #re = data.reverse()
print("Reverse order: ", data)
data.sort()
print("Sorting order: ", data)

str = "launchcode institute"
str.strip("c")
dt = str[6].capitalize()
pt =str.title()
print(str)
print(pt)
letters.reverse()
print(letters)
# print(letters.sort())
letters.sort()
print(letters)
letters.copy()
print(letters)
print(letters + data)
letters.insert(4, ("m","u","o"))
print(letters)

shopping_cart = ["apple pc", 'Headphone', "charger"]
shopping_cart.append("mouse")
shopping_cart.append("ipod")

print(shopping_cart)

users = ["rina55", "bisho76", "usacode"]

# if "rina55" in users:
for x in users:
    print(  "welcome to the app", x)
else:
    print("Try again")
p = "Bangladesh"
for r in p:
    print(r)

fruits = ["apple", "banana", "orange", "papaya", "kiwi", "jack fruits"]

#print(fruits[2:4]) # start:stop:step
print(fruits[2:5:2])
#skipping
print(fruits[:5:2])
fruits.append("lichi")
print(fruits[::3])
print("\n********* Tuple ********\n")

#Tuple

tup_obj = ("hello", 4,7, 7,[1,5,9], "languages")
print(type(tup_obj))
print(tup_obj)
print(tup_obj.count(7))
print(tup_obj[1:5])
print(tup_obj[4])
code = (7,8,2,3)
#tup_obj.__add__(code)
print(tup_obj.__add__(code))
print(tup_obj)
#tup_obj.index(4,8,6)
print(tup_obj)


#Dictionaries
print("\n********* Dictionary ********\n")
my_dicts = {"id":1001,
          "name":"rina",
        "email":"ri123@yahoo.com" }

print(my_dicts)
print(type(my_dicts))

print("\n********* Set ********\n")

# Set
set_days = {"monday", "monday", 2,5,2,7}
print(set_days.copy())
print(type(set_days))

