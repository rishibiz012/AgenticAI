#Tuple in python

a = (1, 2, 3, 4, 5)
print(a)
a = tuple()
print(a)
a = (1,)
print(a)
a = (1)
print(a)
a = (1, 2, 3, 4, 5)
print(a[0])
print(a[1])

# a[0] = 10 #tuples are immutable

for i in a:
    print(i)

a = ("Hello", 1)
print (a)
a = ("Hello", "World")
print (a)

def divmod(a, b):
    return a//b, a%b

res = divmod(10, 3)
print(res)
print(res[0])
print(res[1])

a = (1, 2)
c,d = a
print(c)
print(d)
#print(e)