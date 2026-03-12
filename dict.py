# mydict={
#     "Name":"Mariyam",
#     "Professional":"Developer",
#     "empid":1031
# }
# print(mydict)
# print(type(mydict))

# Duplicate enteries
mydict={
    131:"Mariyam",
    156:"Shrushti",
    "148":"Janhvi",
    "116":"Swanandi",
    131:"Pratiksha",
    116:"Kohana"
}
print(mydict)
# Acessing value through key
a=mydict[131]
print(a)

# replace old value
mydict[131]="Khan"
print(mydict)

# Prints only keys
# for x in mydict:
#     print(x)

# Prints only values
# for x in mydict.values():
#     print(x)

# Prints both keys and values
# for x,y in mydict.items():
#     print(x,y)

# Inserting new pair
mydict["mobile_no"]=9956784568
print(mydict)

# pop() to remove a pair
mydict.pop(116)
print(mydict)
