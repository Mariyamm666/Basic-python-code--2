name="Mariyam"
data=['a','e','i','o','u']
v=0
c=0
for i in name:
    if i in data:
        v+=1
    else:
        c+=1
print("Vowels:",v)
print("Consonents:",c)
