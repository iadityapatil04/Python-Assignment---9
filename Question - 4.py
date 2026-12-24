def cube (No):
    Result = 0
    Result = No * No * No

    return Result

def main():
    Value = int(input("Enter number : "))

    Ans = cube(Value)
    print("Cube is :",Ans)


if __name__ == "__main__":
    main()