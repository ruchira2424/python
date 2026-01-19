def div(no1):
    if no1%3==0 and no1%5==0:
        return True
    else:
        return False
    
def main():
    x=15
    ans=div(x)
    print("divisible by 3 and 5 :",ans)

if __name__=="__main__":
    main()