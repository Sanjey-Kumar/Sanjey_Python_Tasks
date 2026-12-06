'''n = int(input("Enter your Number: "))
temp = n
s = 0
while temp>0:
    d = temp%10
    s = s*10+d
    temp//=10
print(s)
if s==n:
    print("Palindrome")
else:
    print("Not a Palindrome")'''

'''print("--------------------Factorial---------------------")
n = int(input("Enter Factorial Number: "))
temp = n
sum = 0
while temp >0:
    digit=temp%10
    fact=1
    for i in range(1,digit+1):
        fact = fact * i 
    sum = sum+fact       
    temp=temp//10
print(sum)
if sum==n:
    print("Strong Number")
else:
    print("Not a Strong Number")'''''

'''print("------------------------Sum of 1 to 50")
sum=0
for i in range(0,51,2):
    sum = i+sum
print(sum)'''

'''print("-----------------------------Automorphic Number-------------------")
n = int(input("Enter your Number: "))
sq = n*n
temp = n
power = 1
while temp>0:
    temp = temp//10
    power = power*10
print(sq)
if sq%power==n:
    print("Automorphic Number")
else:
    print("Not a Automorphicc Number")'''

'''for i in range(2,6):
    for j in range(1,i+1):
        print(j,end=" ")
    print()'''''

'''n = int(input("Enter the number: "))
temp = n
rev =0
while temp>0:
    rev= temp%10
    temp = temp//10
    print(rev,end = " ")'''''

'''n = int(input("Enter Multiplication table: "))
for i in range(1,11):
    print(n,"*",i,"=",n*i)'''