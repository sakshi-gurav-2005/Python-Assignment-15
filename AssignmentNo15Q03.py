# Program that accept list of elements and return list of odd numbers by filter () : 

def Odd(no):
    return no%2!=0

def main():
    Data=[]
    Size=int(input("Enter size of list : "))
    for i in range(Size):
        Value=int(input("enter elements of list : "))
        Data.append(Value)

    print("Final list is : ",Data)

    FData=list(filter(Odd,Data))
    print("Data After filter : ",FData)


if __name__ == "__main__":
    main()