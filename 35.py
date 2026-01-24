from functools import reduce

def maximum(a,b):
    return a if a>b else b

nums=[10,20,30,40,50]
ans=reduce(maximum,nums)
print(ans)

    