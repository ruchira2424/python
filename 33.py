def is_off(n):
    return n%2!=0

nums=[1,2,3,4,5,6,7]

odd_nums=list(filter(is_off,nums))
print(odd_nums)