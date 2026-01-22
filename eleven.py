def prime(no1):
    count=0
    for i in range(1,no1+1):
        if no1%i==0:
            count=count+1
        if count==2:
            return True
    return False
def main():
    a=int(input("enter a number:"))
    ans =prime(a)
    print("is prime",ans)


if __name__=="__main__":
    main()