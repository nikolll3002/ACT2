import os

x = int(os.getenv("FIRST_NUMBER"))
y = int(os.getenv("SECOND_NUMBER"))

def add(a,b): 
    return a + b
def sub(a,b):
    return a - b
def div(a,b):
    return a / b
def mul(a,b):
    return a * b

print(add(x,y))
print(sub(x,y))
print(div(x,y))
print(mul(x,y))