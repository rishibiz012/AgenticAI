#List datastructure in python

a = []
print(a)
a=[1,3,5]
print(a)
a=list()
print(a)
a.append(10)
print(a)
a.append(20)
print(a)
a[0] = 30
print(a)
a.remove(30)#deleting by value
print(a)
a.append(40)
a.append(50)
print(a)
del a[0]#deleting by index
print(a)

for i in a:
    print (i)

for i, j in enumerate(a):
    print (i, j)

print ("Length of list:", len(a))
a.clear()
print (a)
a = [1, 2, 3, 4, 5]
a.reverse()
print (a)