minimum = lambda a,b : a if(a<b) else b

def main():
    a = int(input("enter the first number :"))
    b = int(input("enter the second number :"))

    c = minimum(a,b)
    print("minimum number is ",c)

if __name__ == "__name__":
    main()