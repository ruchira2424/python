def vowel(char):
    if char in ('a','e','i','o','u'):
        return True
    else :
        return False
    
def main():
    a=input("enter a character:")
    if vowel(a):
        print("it is a vowel :",a)
    else:
        print("it is an alphabet:",a)


if __name__=="__main__":
    main()