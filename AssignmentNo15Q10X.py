# program that accept list and filter only even number and its count using lambda :



Even = lambda No : No%2==0
        
def main():

    Data=[]
    Size=int(input("Enter size of element : "))
    for i in range(Size):
        Value=int(input("Enter list element : "))
        Data.append(Value)

    print("Final list is : ",Data)

    Mdata=list(filter(Even,Data))
    print("Data after reduce : ",Mdata)
    print("Count of even elements is : ",len(Mdata))
    

if __name__ == "__main__":
    main()
