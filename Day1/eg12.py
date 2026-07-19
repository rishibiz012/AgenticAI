#Functions in Python with default arguments

def raiseTo(a, b=2):
    return a**b

res = raiseTo(2, 3)
print(res)
res = raiseTo(2)
print(res)