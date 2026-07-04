name = ['aakarsh', 'ishu', 'shree']

message = "Mr. " + name[0].title() +" you are invited for the dinner."
print(message)
message = "Mr. " + name[1].title() +" you are invited for the dinner."
print(message)
message = "Mr. " + name[2].title() +" you are invited for the dinner."
print(message)

print(name[2]+ " won't be able to attend")
name[2] = 'mohit'

message = "Mr. " + name[0].title() +" you are invited for the dinner."
print(message)
message = "Mr. " + name[1].title() +" you are invited for the dinner."
print(message)
message = "Mr. " + name[2].title() +" you are invited for the dinner."
print(message)

print("we have found a bigger dinning table.")
name.insert(0, 'suraj')
name.insert(1, 'shree')
name.insert(2, 'mukesh')

message = "Mr. " + name[0].title() +" you are invited for the dinner."
print(message)
message = "Mr. " + name[1].title() +" you are invited for the dinner."
print(message)
message = "Mr. " + name[2].title() +" you are invited for the dinner."
print(message)
message = "Mr. " + name[3].title() +" you are invited for the dinner."
print(message)
message = "Mr. " + name[4].title() +" you are invited for the dinner."
print(message)
message = "Mr. " + name[5].title() +" you are invited for the dinner."
print(message)

print("due to problem we can now only invite 2 people for the dinner.")

# Always pop index 0 to remove the current "first" person in the list
remove1 = name.pop(0)
print("sorry "+ remove1.title() +" you are not invited.")
remove1 = name.pop(0)
print("sorry "+ remove1.title() +" you are not invited.")
remove1 = name.pop(0)
print("sorry "+ remove1.title() +" you are not invited.")
remove1 = name.pop(0)
print("sorry "+ remove1.title() +" you are not invited.")

print(name)

# Now only 2 people remain at index 0 and 1
message = name[0].title() + " sir you are invited"
print(message)
message = name[1].title() + " sir you are invited"
print(message)

del name[0]
del name[0]
print(name)
