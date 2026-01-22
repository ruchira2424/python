def fact(no1):
    factors=[]
    for i in range(1,no1+1,1):
        if no1%i==0:
            factors.append(i)
    return factors
                   

def main():
    a=int(input(print("enter a number:")))
    ans=fact(a)
    print("factors of this number is :",ans)

if __name__=="__main__":
    main()