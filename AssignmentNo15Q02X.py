# Program that accept list and return list with square of each element using filter (using lambda) : 

Even = lambda no : no%2==0

def main():
    Data=[]
    Size=int(input("Enter size of list : "))
    for i in range(Size):
        Value=int(input("enter elements of list : "))
        Data.append(Value)

    print("Final list is : ",Data)

    FData=list(filter(Even,Data))
    print("Data After filter : ",FData)

if __name__ == "__main__":
    main()