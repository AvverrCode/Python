# bicycles = ['trek', 'connandale', 'redline', 'specialized']
# print(bicycles)
# print(bicycles[0])
# print(bicycles[1].upper())
# print(bicycles[3])
# print(bicycles[-1])  gives the last element in the list
# message = "My first bicycle was a "+ bicycles[0].title()+"."
# print(message)


# names = ['aakarsh', 'amreshwar', 'shree']
# print(names[0])
# print(names[1])
# print(names[2])
# message = "my friend name is "+names[0].title()+"."
# print(message)
# message = "my friend name is "+names[1].title()+"."
# print(message)
# message = "my friend name is "+names[2].title()+"."
# print(message)

# vehicles = ['car', 'helicopter', 'airplane', 'bike']
# message0 = "i want to own a "+vehicles[0]+"."
# message1 = "i want to own a "+vehicles[1]+"."
# message2 = "i want to own a "+vehicles[2]+"."
# print(message0)
# print(message1)
# print(message2)

# name = ['aakarsh','shree']
# print(name)
# name[0]= 'amreshwar'
# print(name)
# name.append('ishu')
# print(name)

# motorcycles = []
# motorcycles.append('honda')
# motorcycles.append('yamaha')
# motorcycles.append('suzuki')
# print(motorcycles)

# name = ['aakarsh','shree']
# name.insert(0, 'ishu')
# print(name)
# name.append('ishu')
# print(name)
# del name[0]
# print(name)

# name = ['aakarsh','shree', 'ishu']
# print(name)
# popped_name = name.pop()
# print(name)
# print(popped_name)

# motorcycles = ['honda', 'yamaha', 'suzuki']
# print(motorcycles)
# last_owned = motorcycles.pop()
# print(motorcycles)
# print("The last motorcycle I owned was a " + last_owned.title() + ".")
# first_owned = motorcycles.pop(0)
# print(motorcycles)
# print("The first motercycle I owned was a "+first_owned.title()+".")

# motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']
# print(motorcycles)
# too_expensive = 'ducati'
# motorcycles.remove(too_expensive)
# print(motorcycles)
# print("A " + too_expensive.title() + " is too expensive for me.")

# name = ['aakarsh', 'ishu', 'shree']

# message = "Mr. " + name[0].title() +" you are invited for the dinner."
# print(message)
# message = "Mr. " + name[1].title() +" you are invited for the dinner."
# print(message)
# message = "Mr. " + name[2].title() +" you are invited for the dinner."
# print(message)

# print(name[2]+ " won't be able to attend")
# name[2] = 'mohit'

# message = "Mr. " + name[0].title() +" you are invited for the dinner."
# print(message)
# message = "Mr. " + name[1].title() +" you are invited for the dinner."
# print(message)
# message = "Mr. " + name[2].title() +" you are invited for the dinner."
# print(message)

# print("we have found a bigger dinning table.")
# name.insert(0, 'suraj')
# name.insert(1, 'shree')
# name.insert(2, 'mukesh')

# message = "Mr. " + name[0].title() +" you are invited for the dinner."
# print(message)
# message = "Mr. " + name[1].title() +" you are invited for the dinner."
# print(message)
# message = "Mr. " + name[2].title() +" you are invited for the dinner."
# print(message)
# message = "Mr. " + name[3].title() +" you are invited for the dinner."
# print(message)
# message = "Mr. " + name[4].title() +" you are invited for the dinner."
# print(message)
# message = "Mr. " + name[5].title() +" you are invited for the dinner."
# print(message)

# print("due to problem we can now only invite 2 people for the dinner.")

# # Always pop index 0 to remove the current "first" person in the list
# remove1 = name.pop(0)
# print("sorry "+ remove1.title() +" you are not invited.")
# remove1 = name.pop(0)
# print("sorry "+ remove1.title() +" you are not invited.")
# remove1 = name.pop(0)
# print("sorry "+ remove1.title() +" you are not invited.")
# remove1 = name.pop(0)
# print("sorry "+ remove1.title() +" you are not invited.")

# print(name)

# # Now only 2 people remain at index 0 and 1
# message = name[0].title() + " sir you are invited"
# print(message)
# message = name[1].title() + " sir you are invited"
# print(message)

# del name[0]
# del name[0]
# print(name)

cars = ['bmw', 'audi', 'toyota', 'subaru']
cars.sort()
print(cars)
cars.sort(reverse=True)
print(cars)