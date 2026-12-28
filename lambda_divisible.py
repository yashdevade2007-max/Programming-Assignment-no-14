Divisible = lambda a : (a % 5 == 0)

def main():
    a = int(input("enter the number :"))
    b = Divisible(a)

    print(b)

if __name__ == "__main__":
    main()