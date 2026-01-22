def fact(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    return fact

def main():
    a=int(input("enter a number :"))
    ans=fact(a)
    print("factorial is :",ans)

if __name__=="__main__":
    main()