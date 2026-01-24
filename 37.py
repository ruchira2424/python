def length(s):
    return len(s)>5

words=['apple','banana','cherry','date','elderberry']
ans=list(filter(length,words))
print(ans)