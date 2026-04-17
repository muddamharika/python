#positive or negative
'''
num=int(input('Enter a number:'))

if num>0:
    print('positive')
elif num<0:
    print('negative')
else:
    print('zero')'''
#Even or odd
'''
num=int(input('Enter a number:'))

if num%2==0:
    print('Even number')
else:
    print('odd')'''

#Sum of first n natural numbers
'''
num=int(input('Enter a number:'))
i=1
sum=0
while i<=num:
    sum=sum+i
    i=i+1
print(sum)'''

# sum of natural numbers
'''
n=int(input('Enter a numer:'))

sum=(n*(n+1)/2)
print(sum)'''

#Sum of natural numbers in given range
'''
n1=int(input('Enter a number:'))
n2=int(input('Enter a number:'))

sum=((n2*(n2+1))/2) - ((n1*(n1-1))/2)     
print(sum) '''                               #sum=n(n+1)/2 ,for sum of range from A TO B=B(B+1)/2 - (A-1)A/2

#greatest among 2 numbers
'''
n1=int(input('Enter a number:'))
n2=int(input('Enter a number:'))

if n1>n2:
    print('n1 is gratest')
else:
    print('n2 is gratest')'''
#gratest among 3 numbers
'''
n1=int(input('Enter a number:'))
n2=int(input('Enter a number:'))
n3=int(input('Enter a number:'))

if n1>=n2 and n1>=n3:
    print('n1 is gratest')
elif n2>=n1 and n2>=n3:
    print('n2 is gratest')
else:
    print('n3 is gratest')'''
#leap year
'''
year=int(input('Enter a year:'))

if year%400==0 or (year%4==0 and year%100!=0):
    print('leap year')
else:
    print('not leap year')'''
#prime number
'''
num=int(input('Enter a number:'))
d=1
count=0
while d<=num:
    if num%d==0:
        count=count+1
    d=d+1
if count==2:
    print('prime number')
else:
    print('Not prime number')'''
#sum of digits of a number
'''
num=int(input('Enter a number:'))
sum=0
while num>0:
    digit = num%10
    sum+=digit
    num//=10
print(sum)'''

#palindrome
'''
string=input('Enter a string:')

if string==string[::-1]:
    print('Palindrome')
else:
    print('not a palindrome')'''

#Fibonacci series
'''
n=int(input('Enter a number:'))
a,b=0,1
count=0
print('Fibonacci series:')

while count<=n:
    print(a,end="")
    c=a+b
    a=b
    b=c
    count=count+1'''
#Factorial of a number
'''
num=int(input('Enter a number:'))
f=1
i=1
while num>i:
    f=f*num
    num=num-1
print(f)'''
#

    
