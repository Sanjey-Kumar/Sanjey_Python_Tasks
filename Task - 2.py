#Star Pattern
'''
for i in range(1,5):
    for j in range(1,3):
        print(i, end= " ")
    print() '''
'''''
for i in range(1,5):
    for j in range(1,6):
        if i==3 and j==3:
         print("@",end = " ")
        elif i ==1 and j ==2:
            print("@", end = " ")
        elif i<=4 and j==1:
           print("@", end = " ")
        else:
           print(i,end= " ")
    print()

'''
'''''
for i in range(1,5):
    for j in range(i):
        print("*", end = " ")
    print()
    '''
'''''
for i in range(1,5):
    for j in range(1,6):
        if i<=4 and j==1:
            print("*",end = " ")
        elif i==4 and j<=5:
            print("*", end = " ")
        else:
            print(" ",end = " ")
    print()
    '''''
#Spy Numbers
'''''
print("------------------------Spy Number Program-----------------")
n = int(input("Enter your No: "))
t = n
sum = 0
product =1
while t>0:
    d = t%10
    sum+= d
    product*= d
    t//= 10
if sum == product:
    print("Spy Number")
else:
    print("Not a Spy Number")
    '''''
#Harshad Number
'''''
print("-----------------------Harshad Number--------------------------")
n = int(input("Enter your No: "))
t = n
sum = 0
product = 1
while t>0:
    d = t%10
    sum+= d
    t//=10
if n%sum==0:
    print("Harshad Number")
else:
    print("Not a Harshad Number")

'''''
#Armstrong Number
'''''
print("----------------------------------Armstrong Number---------------------")
n = int(input("Enter your no: "))
t=n 
c=0
while t>0:
    t//=10
    c+=1
print(c)
'''''
'''''
n = int(input("Enter your No: "))
temp = n
c = 0

while temp > 0:
    temp //= 10
    c += 1
temp = n
sum = 0

while temp > 0:
    d = temp % 10
    sum += d ** c
    temp //= 10

if sum == n:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")
    '''''
#Patterns
'''''
print("-----------------------Patterns-------------------------")
for i in range(1,5):
    for j in range(i+1,5):
        print(" ",end = " ")
    for k in range(1,i):
        print("*", end = " ")
    print()
    '''''
'''''
for i in range(1,5):
    for j in range(i+1,5):
        print(" ", end= " ")
    for k in range(1,i):
        print("* ",end = " ")
    print()
    '''''
'''''
for i in range(1,5):
    for k in range(1,i):
        print("*", end= " ")
    print()
    '''''
'''
for i in range(1,5):
    for k in range(1,i):
        print("", end = " ")
    for j in range(1+i,5):
        print("*",end=" ")
    print()
    '''
'''for i in range(1,5):
    for k in range(1,i):
        print(" ",end = " ")
    for j in range(1+i,5):
        print("*",end = " ")
    print()'''
'''for i in range(1,5):
    for j in range(1+i,5):
        print("*",end = " ")
    print()'''
'''''
for i in range(1, 5):
    for j in range(1+i, 5):
        print("", end=" ")
    for k in range(1, i+1):
        print("*", end=" ")
    print()

for t in range(1, 4):
    for l in range(1, t+1):
        print("", end=" ")
    for m in range(1+t, 4):
        print(" *", end="")
    print()
    '''''
#palindrome
'''print("------------------palindrome---------------------------")
n = int(input("Enter your No: "))
t=n
s=0
while t>0:
    d=t%10
    s=s*10+d
    t//=10
    print(s)
if s==n:
        print("Palindrome")
else:
        print("Not a Palindrom")'''

#Bus Number
'''''
n = int(input("Enter your No:"))
if n%7==0 or n%10==7:
    print("Bus Number")
else:
    print("Not a Bus Number")
    '''''
#Fibonacci Series

'''print("------------Fibonacci-----------------")
n = int(input("Enter your No: "))
a= 0
b = 1
for i in range(1,n+1):
    print(a)
    c = a+b
    a=b
    b=c'''
#Prime Number
'''n = int(input("Enter your no: "))
c = 0
for i in range(1,n+1):
    if n%i==0:
        c+=1
if c==2:
        print("Prime Number")
else:
        print("Not a prime Number")
'''
#Automorphic Number
n = int(input("Enter your number: "))
sqr = n * n
temp =n
digit = 0
while temp>0:
      digit+=1
      temp//=10
last_digits = sqr % (10 ** digit)
if last_digits==n:
      print("Automorphic Number")
else:
      print("Not a Automorphic Number")