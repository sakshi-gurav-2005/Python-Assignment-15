# program that accept list of elements and return multiplication of each element by reduce using lambd :

from functools import reduce

def LenStr(No1,No2):

    return No1*No2


def main():

    Data=[]
    Size=int(input("Enter size of element : "))
    for i in range(Size):
        Value=int(input("Enter list element : "))
        Data.append(Value)

    print("Final list is : ",Data)

    Rdata=reduce(LenStr,Data)
    print("Data after reduce : ",Rdata)
    

if __name__ == "__main__":
    main()