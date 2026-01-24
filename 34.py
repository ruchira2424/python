from functools import reduce 

def add(a,b):
    return a+b

nums=[1,2,3,4,5,6]
ans=reduce(add,nums)
print(ans)