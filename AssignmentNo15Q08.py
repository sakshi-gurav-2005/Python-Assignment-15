# program that accept list return number divisible by 3 and 5 by filter

def Divisible (no):
    if (no%3==0) and (no%5==00) :
        return no


def main():

    Data=[]
    Size=int(input("Enter size of element : "))
    for i in range(Size):
        Value=int(input("Enter list element : "))
        Data.append(Value)

    print("Final list is : ",Data)

    Fdata=list(filter(Divisible ,Data))
    print("Data after filter : ",Fdata)
    

if __name__ == "__main__":
    main()