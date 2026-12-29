# program that accept list and return maximum number from list by reduce using lambda  :

from functools import reduce

Maximum = lambda No1,No2 : No1 if No1>No2 else No2                                           

def main():
    Data=[]
    Size=int(input("Enter size of list : "))
    for i in range(Size):
        Value=int(input("Enetr elements os list : "))
        Data.append(Value)

    print("Final list is : ",Data)

    RData=reduce(Maximum,Data)
    print("Data after reduce : ",RData )

if __name__=="__main__":
    main()