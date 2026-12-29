# program that accept list and return minimum number from list by reduce  : 


from functools import reduce

def Minimum(No1,No2):
    if No1<No2:
        return No1                                                 
    else:
        return No2

def main():
    Data=[]
    Size=int(input("Enter size of list : "))
    for i in range(Size):
        Value=int(input("Enetr elements os list : "))
        Data.append(Value)

    print("Final list is : ",Data)

    RData=reduce(Minimum,Data)
    print("Data after reduce : ",RData )

if __name__=="__main__":
    main()