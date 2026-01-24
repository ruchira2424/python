from functools import reduce 

def min(a,b):
    return a if a<b else b

nums=[10,20,30,40,50]
ans=reduce(min,nums)
print(ans)