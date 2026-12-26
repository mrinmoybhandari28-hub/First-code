num= int (input("Enter a number "))
sum=0
while num>0:
    sum=sum+num%10
    sum//=10
    print(sum)
