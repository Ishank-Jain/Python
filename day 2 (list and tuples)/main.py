# print("list and tuples")


# # list
# list = [5,4,3,2,1,"ishank", 9.78]
# print("here is the list : ", list)
# print("length of the list : ", len(list))
# print("type of the list : ", type(list))
# print(list)
# print(list[0:5])

# list.pop()
# print(list)

# list.append(100) #add karne ke liye
# print(list)

# list.insert(0, 1000)
# print(list)

# copy = list.copy()
# print(copy)

# list.reverse()
# print(list)

# list.remove(1000)
# print(list)

# list = [5,4,3,2,1, 9.78]
# list.sort()
# print(list)

# print(list.count(2)) #2 kitni baar hai

# print("index in list is ", list.index(4))


# tpl = tuple(list)
# print(tpl)

#nested lists
# list = [1,2,3,4,5, [10, 20, 30] ,7,8,]
# print(list[5][2]) # 30

#tuple creation
#bina bracket ke bhi chalta hai tuple
tp = 0,1,2,3,4,5,6,7,8,9,10.55, 1,1,1,1

# print(tp)
# print(type(tp))
# print(len(tp))

#tuple unpacking
# a, b, c = 5,6,7 #tuple me aese bhi chalta hai 
# print(a)
# print(b)
# print(c)

# print("max is ", max(tp))
# print("min is ", min(tp))
# print("sum of all is ", sum(tp))

print(tp.count(1)) #kitni baar aya hai
print(tp.index(10.55)) #iska index kya hai tuple me