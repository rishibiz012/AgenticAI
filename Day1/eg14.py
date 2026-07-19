#Set datastructures in Python
s = {1, 2, 3, 4, 5}
print(s)
s = set()
print(s)
s.add(10)
s.add(20)
print(s)
s.add(10) #adding duplicate value will not give error but will not be added to set
print(s)
for i in s:
    print(i)
s.remove(10) #deleting by value
print(s)

s = {1, 2, 3, 4, 5}
s1 = {1, 2, 3}
s2 = {3, 4, 5}
print(s1.union(s2)) #union of two sets
print(s1.intersection(s2)) #intersection of two sets    
print(s.issuperset(s1))
print(s1.issubset(s))
print(s1.isdisjoint(s2))
print(s-s2)