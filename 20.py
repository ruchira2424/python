def even(no):
    n=[]
    for i in range(1,no+1):
        if i%3==0:
            n.append(i)
    return n
    
def main():
    a=int(input("enter a number :"))
    ans=even(a)
    print("even numbers are :",ans)

if __name__=="__main__":
    main()