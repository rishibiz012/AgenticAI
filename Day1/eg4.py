#Typecasting in Python

a = 10
b = 20.5
print("Before Typecasting:")
print("a:", a, "Type of a:", type(a))
print("b:", b, "Type of b:", type(b))

a = float(a)#Type casting
b = int(b)#Type casting
print("After Typecasting:")
print("a:", a, "Type of a:", type(a))
print("b:", b, "Type of b:", type(b))

c = str(a)#Type casting
d = "1234"
print("c:", c, "Type of c:", type(c))
print("d:", d, "Type of d:", type(d))

e = int(d)#Type casting
print("e:", e, "Type of e:", type(e))