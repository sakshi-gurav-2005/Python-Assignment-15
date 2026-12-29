# Program that accept list of numbers and return list of square of each number (using map):

def Square(no):
    return no**2

def main():
    Data=[]
    size=int(input("enter size of list : "))
    for i in range(size):
        value=int(input("enetr elements of list : "))
        Data.append(value)
    print("final list is : ",Data)

    MData=list(map(Square,Data))
    print("Data after map : ",MData)

if __name__ == "__main__":
    main()
