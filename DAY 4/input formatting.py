Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
name = input()
xyz
name
'xyz'
name = input("Enter the name: ")
Enter the name: poojitha
name
'poojitha'
name = input("Enter the name : ")
Enter the name : 1234567
name
'1234567'
marks = int(input("Enter the marks : "))
Enter the marks : 45
marks
45
type(marks)
<class 'int'>
price = float(input("enter the price :"))
enter the price :45.67
price
45.67
type(price)
<class 'float'>
# how to take integer,float,string values
name = input()
a b c d
names
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    names
NameError: name 'names' is not defined. Did you mean: 'name'?
name
'a b c d'
# the the names are taking in to one string
names = input().split(' ')
poojitha sahithi yamini shivani
names
['poojitha', 'sahithi', 'yamini', 'shivani']
names = input().split()
a b c d
names
['a', 'b', 'c', 'd']
marks = input().split()
1 2 3 4 5
>>> marks
['1', '2', '3', '4', '5']
>>> marks = map(int,input().split())
1 2 4 3 5
>>> marks
<map object at 0x000001F09FFEC820>
>>> # here we get object location so that here we use list
>>> marks = list(map(int,input().split()))
1 2 3 4 5 6
>>> marks
[1, 2, 3, 4, 5, 6]
>>> prices = list(map(int,input().split('@')))
12.2 23.4 45.67
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    prices = list(map(int,input().split('@')))
ValueError: invalid literal for int() with base 10: '12.2 23.4 45.67'
>>> prices = list(map(int,input().split('@')))
1 2 3 4
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    prices = list(map(int,input().split('@')))
ValueError: invalid literal for int() with base 10: '1 2 3 4'
>>> 
>>> prices = list(map(int,input().split(' ')))
1 2 3 4
>>> prices
[1, 2, 3, 4]
>>> 
>>> prices = list(map(float,input().split()))
11.1 12.1 13.1
>>> prices
[11.1, 12.1, 13.1]
>>> prices = tuple(map(float,input().split()))
1.1 1.2 1.4
>>> prices
(1.1, 1.2, 1.4)
>>> prices = set(map(int,input().split()))
1 2 3 4
>>> prices
{1, 2, 3, 4}
