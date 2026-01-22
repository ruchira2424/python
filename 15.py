def palindrome(no1):
    rev=0
    og=no1
    while(no1>0):
        rev=rev*10+no1%10
        no1=no1//10
    if rev==og:
        return True 
    else:
        return False
    

def main():
    a=int(input("enter a number"))
    ans=palindrome(a)
    print("is palindrome:",ans)

if __name__=="__main__":
    main()