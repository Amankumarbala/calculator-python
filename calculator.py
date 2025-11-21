def add(a,b): return a+b
def sub(a,b): return a-b
def mul(a,b): return a*b
def div(a,b):
    if b==0: return "Cannot divide by zero"
    return a/b

def main():
    print("Simple Calculator")
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Add:", add(a,b))
    print("Sub:", sub(a,b))
    print("Mul:", mul(a,b))
    print("Div:", div(a,b))

if __name__ == "__main__":
    main()
