 # Program that accept list and return addition of each elemts using reduce()

from functools import reduce
def Addition(No1,No2):
    return No1 + No2

def main():
    Data=[]
    Size=int(input("Enetr size of list : "))
    for i in range(Size):
        Value=int(input("Enter element of list : "))
        Data.append(Value)
    print( "Final list is : ",Data)

    RData= reduce(Addition,Data)
    print("Data after reduced : ",RData)

if __name__ == "__main__" : 
    main()