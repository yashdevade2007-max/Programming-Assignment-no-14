maximum = lambda a,b : a if(a>b) else b

def main():
    a = int(input("enter the first number :"))
    b = int(input("enter the second number :"))

    c = maximum(a,b)
    print("maximum number is ",c)

if __name__ == "__name__":
    main()