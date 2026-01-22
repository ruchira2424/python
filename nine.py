def series(no):
    series_list=[]
    for i in range(1,no+1,1):
        series_list.append(i)
    return series_list

def main():
    a=int(input("enter a number: "))
    ans=series(a)
    print("series",ans)


if __name__=="__main__":
    main()