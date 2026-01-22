def table(no1):
    for i in range(1,11):
        print(no1,"X",i,"+",no1*i)

def main():
    a=int(input("enter a number:" ))
    table(a)
    print("the table of this number is :")

if __name__=="__main__":
    main()