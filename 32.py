def is_even(n):
    return n%2==0

nums=[1,2,3,4,5,6,]

is_even=list(filter(is_even,nums))
print(is_even)