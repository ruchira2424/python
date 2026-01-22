def sum(no):
    s=0
    while(no>0):
        s+=no%10
        no=no//10
    return s


def main():
    a=int(input("enter a number:"))
    ans=sum(a)
    print("sum is : ",ans)

if __name__=="__main__":
    main()  