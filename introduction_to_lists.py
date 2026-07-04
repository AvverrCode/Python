# bicycles = ['trek', 'connandale', 'redline', 'specialized']
# print(bicycles)
# print(bicycles[0])
# print(bicycles[1].upper())
# print(bicycles[3])
# print(bicycles[-1])  #gives the last element in the list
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

# cars = ['bmw', 'audi', 'toyota', 'subaru']
# print(cars)

# cars.sort(reverse=True) #this does anti alphabetical order
# print(cars)

# print("\nhere is original list.")
# print(cars)

# print("\nhere is sorted list.")
# print(sorted(cars))

# print("\nhere is the original list again.")
# print(cars)

# cars = ['bmw', 'audi', 'toyota', 'subaru']
# print(cars)

# cars.reverse() #this reversers whatever the order is
# print(cars)

# len(cars)

# locations = ['Tokyo', 'Iceland', 'Cairo', 'Machu Picchu', 'Norway']
# print("orginal order:")
# print(locations)

# print("\nalphabetical order")
# print(sorted(locations))

# print("\nverifying original is unchanged")
# print(locations)

# print("\nreversed alphabetical order")
# print(sorted(locations, reverse=True))

# print("\nverifying original is unchanged")
# print(locations)

# locations.reverse()
# print("\nreversing the list order")
# print(locations)

# locations.reverse()
# print("\nreversing the order back to normal")
# print(locations)

# locations.sort()
# print("\norder has been sorted alphabetically permanently")
# print(locations)

# locations.sort(reverse=True)
# print("\nreversing the order alphabetically permanently")
# print(locations)

# print("\nno of places i want to visit are "+ str(len(locations)))



# #create a list of languages
# languages = ['Python', 'Spanish', 'Java', 'Hindi', 'C++']
# print("original list:")
# print(languages)

# #1. Accessing elements using index
# print("\nThe first language in the list is: "+languages[0])

# #2. Modifying an element using index
# languages[1] = 'English'
# print("\nUpdated list after changing Spanish to English")
# print(languages)

# #3. Append() - used for adding a element at the end
# languages.append('French')
# print("\nList after append()")
# print(languages)

# #4. Insert() - used for adding an element to a certain position in the list
# languages.insert(2, 'Urdu')
# print("\nList after insert()")
# print(languages)

# #5. Del statement - used for removing an element from the list
# del languages[2]
# print("\nAfter deleting urdu, 3rd element from list")
# print(languages)

# #6. Pop() - used for removing the last element and storing it
# favourite_language = languages.pop(3)
# print("\nMy all time favourite language is: "+ favourite_language)
# print("\nNew list of language after pop is:")
# print(languages)

# #7. Remove()- used for removing an element by value
# languages.remove('C++')
# print("\nList after removing C++")
# print(languages)

# #8. Sorted(list) - Alphabetical order without modifying original
# print("\nTemporary alphabetical order")
# print(sorted(languages))

# #9. Sorted(list, reverse=True) - Reversed alphabetical order without modifying original
# print("\nTemporary alphabetical order in reverse")
# print(sorted(languages, reverse=True))


# #10. Len() - used for finding the length of the list
# print("\nThe number of languages in the list: ")
# print(len(languages))

# #111. list.reverse() - reversing the  original list order permanently 
# languages.reverse()
# print("\nList after reverse(): ")
# print(languages)

# #12. list.sort() - used to permanently sort the list alphabetically 
# languages.sort()
# print("\nThis is after sorting the list alphabetically permanently")
# print(languages)

# #13. language.sort(reverse=True) -  Reversed alphabetical order without modifying original
# languages.sort(reverse=True)
# print("\nThis is after sorting the list alphabetically in reverse permanently")
# print(languages)