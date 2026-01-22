def reverse_no(num):
    rev=0
    while(num>0):
        rev=rev*10+num%10
        num//=10
    return rev
    

def main():
    a=int(input("enter a number"))
    ans=reverse_no(a)
    print("reverse a number is : ", ans )

if __name__=="__main__":
    main()