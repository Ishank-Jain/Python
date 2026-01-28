# print("dictionary and set in python")

dic = {
    "name" : "ishank",
    "age" : "20",
    "college" : "JECRC",
    "roll no." : "73",
}

# print(dic)
# print(type(dic))
# print(len(dic))

# print(dic["name"])
# print(dic["roll no."])
# print(dic["age"])
# print(dic["college"])

# # updation of existing elements
# dic["college"]  = "SKIT"
# print(dic)

# dic.update({"college" : "JECRC"}) 
# print(dic)

# #addition of the new elements
# dic["address"] = "Jaipur"
# print(dic)

# dic.update({"branch" : "AIDS"})
# print(dic)

# # print normal [] se bhi ho jata hai and .get() se bhi ho jata hai
# print("my name is ", dic["name"])
# print("age : ", dic.get("age"))
# print("college name : ", dic["college"])
# print("address of the college : ", dic.get("address"))
# print("my branch is : ", dic["branch"])
# print("and my university roll no. is ", dic.get("roll no."))

# #key, value, items
# print("keys are : ", dic.keys())
# print("values are : ", dic.values())
# print("all items are : ", dic.items())

# copy dictionary and clearing it
# copyDict = dic.copy()
# print(copyDict)

# dic.clear()
# print(dic.clear())
# print(dic)

# what is a SET
myset = {1,2,3,4,5,"ishank", 10.0101, 6,7,8,9}

# print("the set is ", set)
# print(type(set))
# print(len(set))

# in dono me error hai 
# ** set me kabhi bhi indexing nahi hoti **
# print(set[0])
# print(set[-1])

# 'set' object has no attribute 'sort'
# print(set.sort())

set1 = {1,2,3,4}
set2 = {5,6,7,8}

print("union is ", set1.union(set2))
print("union is ", set1.intersection(set2))
print("union is ", set1.difference(set2))

# now first convert set to list
# then, append into list because set has no index and that's why there is no addition or subtraction

mylist = list(myset)
mylist.append("hello")
mylist.append("this is new one")
mylist.append("how are you !!")
print(set(mylist))

