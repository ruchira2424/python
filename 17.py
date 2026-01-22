def sum(n):
    sum=0
    for i in range(1,n+1):
        sum=sum+i
    return sum

def main():
    a=int(input("enter a number:"))
    sum(a)
    print("sum is :",sum(a))

if __name__=="__main__":
    main()