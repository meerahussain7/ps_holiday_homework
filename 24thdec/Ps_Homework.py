# Level 2:


n=int(input())
if n%3==0 and n%5==0:
    print("FizzBuzz")
elif n%3==0:
    print("Fizz")
elif n%5==0:
    print("Buzz")
else:
    print(n)




n = int(input())

a = n // 10
b = n % 10

m = a + b
j = a * b

if m + j == n:
    print("Great")
else:
    print("no")





iv=int(input())
di=int(input())
d=int(input())
total=0
for i in range(1,d+1,1):
    total=total+iv
    iv=iv+di
print(total)    
    







n=int(input())
a=0
b=1
if n==0:
    print('0')
else:
    for i in range(1,n):
       c=a+b
       a=b
       b=c
    print(a,b)





