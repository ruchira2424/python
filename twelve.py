def count(no1):
    
    count=0
    while no1>0:
        no1=no1//10
        count=count+1
    return count


def main():
    a=int(input("enter a number:"))
    ans=count(a)
    print("count is : ",ans)


if __name__=="__main__":
    main()    