def chk_greater(a,b):
    if a>b:
        return a 
    else:
        return b
    
def main():
    result=0
    x=int(input("enter first number: "))
    y=int(input("enter second number:"))
    result=chk_greater(x,y)
    print("greater number is : ",result)

if __name__=="__main__":
    main()
