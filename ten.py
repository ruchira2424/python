def reverse_series(no):
    series_list=[]
    for i in range(no,0,-1):
        series_list.append(i)
    return series_list

def main():
    a=int(input("enter a number:"))
    ans=reverse_series(a)
    print("reverse_series:",ans)

if __name__=="__main__":
    main()