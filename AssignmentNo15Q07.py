# program that accept lust and return string whose length is greater than 5 by filter

def LenStr(no):
    if (len(no) >5):
        return no


def main():

    Data=[]
    Size=int(input("Enter size of element : "))
    for i in range(Size):
        Value=input("Enter list element : ")
        Data.append(Value)

    print("Final list is : ",Data)

    Fdata=list(filter(LenStr,Data))
    print("Data after filter : ",Fdata)
    

if __name__ == "__main__":
    main()