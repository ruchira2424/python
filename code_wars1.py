def create_phone_number(n):
    return"({}{}{}) {}{}{}-{}{}{}{}".format(n[0],n[1],n[2],n[3],n[4],n[5],n[6],n[7],n[8],n[9])
    
    
def main():
    a=list(map(int,input("give me a list of any 10 numbers :" ).split()))
    ans=create_phone_number(a)
    print("phone number is :",ans)
    
       
if __name__=="__main__":
    main()