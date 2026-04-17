#prime number
'''
n=int(input('Enter a number:'))
d=1
count=0
while d<=n:
    if n%d==0:
        count=count+1
    d=d+1
if count==2:
    print('prime')
else:
    print('not prime')'''

#perfect square
'''
n=int(input('Enter a number:'))
root=n*0.5

if root==int(root):
    print('PS')
else:
    print('NPS')'''
#perfect cube
'''
n=int(input('Enter a number:'))
i=1
while i*i*i<n:
    i=i+1
if i*i*i==n:
    print('pc')
else:
    print('npc')'''
#factorial
'''
n=5
f=1
i=1
while n>i:
    f=f*n
    n=n-1
print(f)'''

#fibonacci series
'''
n=5
a,b=0,1
count=0

while count<=n:
    print(a,end="")
    c=a+b
    a=b
    b=c
    count=count+1'''
#LCD using for loop
'''
n1=int(input('Enter a number:'))
n2=int(input('Enter a number:'))
if n1<n2:
    small=n1
else:
    small=n2
for d in range(2,small+1):
    if n1%d==0 and n2%d==0:
        print(d)
        break
'''
#GCD using for loop
'''
n1=int(input('Enter a number:'))
n2=int(input('Enter a number:'))
if n1<n2:
    small=n1
else:
    small=n2
for d in range(small,0,-1):
    if n1%d==0 and n2%d==0:
        print('GCD is:',d)
        break
'''
#LCM using for loop
'''
n1=int(input('Enter a number:'))
n2=int(input('Enter a number:'))
if n1>n2:
    big=n1
else:
    big=n2
for i in range(big,n1*n2+1):
    if i%n1==0 and i%n2==0:
        print(i)
        break'''
#1 to 100 prime numbers
'''
num=1
for n in range(2,101):
    for i in range(2,n):
        if n%i==0:
            break
    else:
        print(n)'''
#first 100 prime numbers
'''
c=0
for n in range(2,1000):
    for i in range(2,n):
        if n%i==0:
            break
    else:
        print(n)
        c+=1
    if c==100:
        break'''
#nth prime number
'''
num=int(input('Enter a number:'))
c=0
for n in range(2,1000):
    for i in range(2,n):
        if n%i==0:
            break
    else:
        c+=1
        if c==num:
            print(n)
            break'''
#sum of digits in a given number
'''
num=int(input('Enter a number:'))
s=0
for i in range(num):
    i=num%10
    s=s+i
    num=num//10
print(s)'''
#sum of digits in a number until you get single digit
'''
num = input("Enter a number: ")

for _ in range(10):   # enough repetitions to ensure single digit
    if len(num) == 1:
        break
    s = 0
    for digit in num:
        s += int(digit)
    num = str(s)

print("Single digit result:", num)'''
#sum of digits at even/odd positions
'''
num=int(input('Enter a number:'))
odd_sum=0
even_sum=0
for i in range(len(str(num))):
    digit=num%10
    if i%2==0:
        odd_sum+=digit
    else:
        even_sum+=digit
    num=num//10
print(odd_sum)
print(even_sum)'''
#biggest digit in given number
'''
num=int(input('Enter number:'))
big=0
for i in range(10):
    if num==0:
        break
    d=num%10
    if d>big:
        big=d
    num=num//10
print(big)'''
#arrange all the digits in a number and find biggest

        
    
    
    
    
    

















