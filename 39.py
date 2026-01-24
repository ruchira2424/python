from functools import reduce

def multiply(a,b):
    return a*b

nums=[1,2,3,4,5,6,7]
ans=reduce(multiply,nums)
print(ans)