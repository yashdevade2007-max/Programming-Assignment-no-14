even = lambda a : (a % 2 == 0)

def main():
    a = int(input("enter the first number :"))

    b = even(a)
    print(b)

if __name__ == "__main__":
    main()