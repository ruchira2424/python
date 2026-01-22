def add(no1,no2):
    return no1+no2

def sub(no1,no2):
    return no1-no2

def mul(no1,no2):
    return no1*no2

def div(no1,no2):
    return no1/no2

def main():
    a=int(input("enter the first number: "))
    b=int(input("enter the second number :"))
    ans=(add(a,b),sub(a,b),mul(a,b),div(a,b))
    print("addition: ",ans[0],",subtraction: ",ans[1],",multiplication: ",ans[2],",division: ",ans[3])

if __name__=="__main__":
    main()