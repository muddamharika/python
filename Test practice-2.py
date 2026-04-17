#Average of 2 subjects
'''
s1=40
s2=35
sum=s1+s2
avg=sum/2
print(avg)'''
#
'''
x=10
if x:
    print('yes')
else:
    print('no')'''
#print(print('Harika'))
#simple interest
'''
p=int(input('Enter a amount:'))
t=int(input('Enter tenure:'))
roi=float(input('Enter roi:'))

Si=p*t*roi/100
print(Si)'''
#discount
'''
amount=int(input('Enter amount:'))
discount=amount*0.1
amount=amount-discount
print(amount)'''
#even or odd
'''
num=int(input('Enter a number:'))
if num%2==0:
    print('even')
else:
    print('odd')'''
#positive or negative
'''
num=int(input('Enter a number:'))
if num>0:
    print('positive')
else:
    print('negative')'''
#biggest number
'''
num1=int(input('Enter a number:'))
num2=int(input('Enter a number:'))
if num1>num2:
    print('num1 is big')
else:
    print('num2 is big')'''
#positive even or other
'''
num=int(input('Enter a number:'))
if num%2==0 and num>0:
    print('positive even')
else:
    print('not')'''

#%3 or %7
'''
num=int(input('Enter a number:'))
if num%3==0 or num%7==0:
    print('divisible')
else:
    print('not divisible')'''
#grouping
'''
num=int(input('Enter a number:'))
if (num%2==0) and (num%3==0 or num%7==0):
    print('divisible')
else:
    print('not divisible')'''
#discount
'''
amount=int(input('Enter amount:'))
mship=input('Do you have mship(yes/no):')
coupn=input('Do you have coupn(yes/no):')

if amount>1000:
    amount=amount-amount*0.1
if mship=='yes':
    amount=amount-amount*0.05
if coupn=='yes':
    amount=amount-amount*0.05
print(amount)'''

#leap year or not
'''
num=int(input('Enter a year:'))

if (num%400==0)or (num%4==0 and num%100!=0):
    print('leap year')
else:
    print('not leap year')'''

#current bill calculation
'''
units=int(input('Enter units:'))

if units<=100:
    amount=units*1
elif units>200 and units<400:
    amount=100*1+(units-100)*2
else:
    amount=100*1+300*2+(units-400)*5
print(amount)'''

#positive even in nested if
'''
num=int(input('Enter a number:'))
if num>0:
    if num%2==0:
        print('positive even')
    else:
        print('positive odd')
else:
    print(other)'''
#
'''
num=int(input('Enter a number:'))
if num%2!=0:
    print('Harika')
else:
    if num>=2 and num<=6:
        print('vinod')
    elif num>=7 and num<=15:
        print('Laddu')
    else:
        print('baby')'''
#reference count
'''
import sys
x=1074
y=1074
z=1074
refcnt=sys.getrefcount(x)
print(refcnt)
del y
refcnt=sys.getrefcount(x)
print(refcnt)'''

#loops
'''
i=1
while i<=5:
    print(i)
    i=i+1'''

#
'''
i=10
while i>=1:
    print(i)
    i=i-1'''
#1 to 10 even numbers
'''
i=1
while i<=10:
    if i%2==0:
        print(i)
    i=i+1'''
#sum of first n natural numbers
'''
n=int(input('Enter a number:'))
sum=0
i=1
while i<=n:
    sum=sum+i
    i=i+1
print(sum)'''
#factorial of a number
'''
num=int(input('Enter a number:'))
i=1
f=1
while i<=num:
    f=f*i
    i=i+1
print(f)'''
#prime number
'''
num=int(input('Enter a number:'))
d=2
while d<=num//2:
    if num%2==0:
        print('not prime')
        break
    d=d+1
else:
    print('prime')'''
#LCD
'''
n1=int(input('Enter a number:'))
n2=int(input('Enter a number:'))
if n1<n2:
    small=n1
else:
    small=n2
d=2
while d<=small:
    if n1%d==0 and n2%d==0:
        print('LCD is :',d)
        break
    d=d+1
else:
    print('No LCD')'''
#GCD
'''
n1=int(input('Enter a number:'))
n2=int(input('Enter a number:'))
if n1<n2:
    small=n1
else:
    small=n2
d=small
while d>=1:
    if n1%d==0 and n2%d==0:
        print('GCD is:',d)
        break
    d=d-1
else:
    print('No GCD')'''
#LCM
'''
n1=int(input('Enter a number:'))
n2=int(input('Enter a number:'))
if n1>n2:
    big=n1
else:
    big=n2
d=big
while True:
    if d%n1==0 and d%n2==0:
        print('LCM is:',d)
        break
    d=d+1
else:
    print('no LCM')'''
#ATM transaction
'''
actual_pin='1234'
main_screen=False
i=1
while i<=3:
    pin=input('Enter your pin:')
    if pin==actual_pin:
        main_screen=True
        break
    else:
        print('incorrect pin')
    i=i+1
else:
    print('your account is blocked')
if main_screen==True:
    balance=1000
    while True:
        print('1.withdraw')
        print('2.deposit')
        print('3.check balance')
        print('4.exit')
        choose=int(input('enter your choice:'))
        if choose==1:
            mny=int(input('How much money do you want ?'))
            if mny%100==0 or mny%500==0:
                if mny<balance:
                    balance=balance-mny
                    print('collect your cash')
                else:
                    print('insufficient funds')
            else:
                print('incorrect denomination')
        elif choose==2:
            mny=int(input('Enter amount :'))
            if mny%100==0 or mny%500==0:
                balance=balance+mny
                print('Money deposited successfully')
            else:
                print('incorrect denomination')
        elif choose==3:
            print('your account balance is:',balance)
        elif choose==4:
            print('Thank you visit again')
            break
        else:
            print('invalid option')'''
#1 to 100 primt numbers
'''
i=1
while i<=100:
    if i>1:
        d=2
        while d<=i//2:
            if i%d==0:
                break
            d=d+1
        else:
            print(i)
    i=i+1'''
#first 100 prime numbers
'''
count=0
i=1
while True:
    if i>1:
        d=2
        while d<=i//2:
            if i%d==0:
                break
            d=d+1
        else:
            print(i)
            count=count+1
            if count==100:
                break
    i=i+1'''
#nth prime number
'''
n=int(input('Enter a number:'))
count=0
i=1
while True:
    if i>1:
        d=2
        while d<=i//2:
            if i%d==0:
                break
            d=d+1
        else:
            count=count+1
            if count==n:
                print(i)
                break
    i=i+1'''
#Guessing number game
'''
import random
while True:
    fix=random.randint(1,9)
    i=1
    while i<=3:
        guess=int(input('Enter a number:'))
        if guess==fix:
            print('you won the game')
            break
        else:
            if guess<fix:
                print('guess is low')
            else:
                print('guess is high')
        i=i+1
    else:
        print('you lost the game')
    ch=input('Do you want to play again(yes/no):')
    if ch=='no':
        print('Done')
        break'''
#sum of digits in a number
'''
num=int(input('Enter a number:'))
s=0
while num>0:
    d=num%10
    s=s+d
    num=num//10
print(s)'''
#sum of digits in a number until you get single digit
'''
num=int(input('Enter a number:'))
while True:
    s=0
    while num>0:
        d=num%10
        s=s+d
        num=num//10
    if s>9:
        num=s
    else:
        print(s)
        break'''
#biggest digit in the given number
'''
num=int(input('Enter a number:'))
big=0
while num>0:
    d=num%10
    if d>big:
        big=d
    num=num//10
print(big)'''
#small
'''
num=int(input('Enter a number:'))
small=9
while num>0:
    d=num%10
    if d<small:
        small=d
    num=num//10
print(small)'''
#add even positions and odd positions
'''
num=int(input('Enter a number:'))
p=1
c1=0
c2=0
while num>0:
    d=num%10
    if d%2==0:
        p=d
        c1=c1+p
    else:
        p=d
        c2=c2+p
    num=num//10
print(c1)
print(c2)'''
#arrange all digits and print big
'''
num=int(input('Enter a number:'))
res=0
i=0
big=0
while i<=9:
    temp=num
    while temp>0:
        d=temp%10
        if d==i:
            res=res*10+d
        if d>big:
            big=d
        temp=temp//10
    i=i+1
print(res)
print(big)'''
#febonacci series
'''
a=0
b=1
i=1

while i<=8:
    print(a,end=' ')
    c=a+b
    a=b
    b=c
    i=i+1'''
#nth even febonacci number
'''
num=int(input('Enter a number:'))
count=0
a,b=0,1
while True:
    c=a+b
    if c%2==0:
        count=count+1
        if count==num:
            print(c)
            break
    a=b
    b=c'''
#febonacci or not
'''
num=int(input('Enter a number:'))
a,b=0,1
while True:
    c=a+b
    if c==num:
        print('F')
        break
    if c>num:
        print('nf')
        break
    a=b
    b=c'''
#factors of a number
'''
num=8
i=1
while i<=8:
    if num%i==0:
        print(i)
    i=i+1'''
#multiplication table
'''
num=3
i=1
total=0
while i<=10:
    total=num*i
    print(num ,'*',i,'=',total)
    i=i+1'''
#count digits in a number
'''
n=1234
count=0
if n==0:
    count=1
else:
    while n>0:
        n=n//10
        count=count+1
    print(count)'''
#no.of even digits ,odd digits and difference
'''
n=14678932
even_count=0
odd_count=0
while n>0:
    d=n%10
    if d%2==0:
        even_count+=1
    else:
        odd_count+=1
    n=n//10
diff=even_count-odd_count
print(diff)'''
#product of all digits
'''
n=1234
p=1
while n>0:
    d=n%10
    p=p*d
    n=n//10
print(p)'''
#count no.of zeros
'''
num=102030
count=0
while num>0:
    if num%10==0:
        count=count+1
    num=num//10
print(count)'''
#multiples of a number
'''
n=int(input('Enter a number:'))
i=3
while i<=n:
    print(i,end=' ')
    i=i+3'''
#nth prime febonacci number
'''
num = int(input("Enter a number: "))
a, b = 0, 1

while a <= num:
    if a > 1:
        d = 2
        while d <= a // 2:
            if a % d == 0:
                break
            d += 1
        else:
            print(a, end=" ")
    
    a,b= b, a+b'''

#palindrome
'''
num=int(input('Enter a number:'))
rev=0
p=num
while num>0:
    d=num%10
    rev=rev*10+d
    num=num//10
else:
    if rev==p:
        print('palindrome')
    else:
        print('not palindrome')'''
    
























































































