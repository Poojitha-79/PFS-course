Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a=79
a
79
float(a)
79.0
complex(a)
(79+0j)
str(a)
'79'
list(a)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    list(a)
TypeError: 'int' object is not iterable
tuple(a)
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    tuple(a)
TypeError: 'int' object is not iterable
dict(a)
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    dict(a)
TypeError: 'int' object is not iterable
set(a)
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    set(a)
TypeError: 'int' object is not iterable
bool(a)
True
bool(0)
False
b=96.5
b
96.5
int(b)
96
complex(b)
(96.5+0j)
str(b)
'96.5'
list(b)
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    list(b)
TypeError: 'float' object is not iterable
tuple(b)
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    tuple(b)
TypeError: 'float' object is not iterable
set(b)
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    set(b)
TypeError: 'float' object is not iterable
bool(b)
True
dict(b)
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    dict(b)
TypeError: 'float' object is not iterable
s='poojitha'
c='1234'
int(s)
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    int(s)
ValueError: invalid literal for int() with base 10: 'poojitha'
int(c)
1234
float(c)
1234.0
complex(c)
(1234+0j)
list(s)
['p', 'o', 'o', 'j', 'i', 't', 'h', 'a']
list(c)
['1', '2', '3', '4']
set(c)
{'3', '1', '4', '2'}
set(s)
{'p', 'h', 't', 'i', 'o', 'a', 'j'}
dict(s)
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    dict(s)
ValueError: dictionary update sequence element #0 has length 1; 2 is required
bool(s)
True
complex(s)
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    complex(s)
ValueError: complex() arg is a malformed string
d=79+5j
int(d)
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    int(d)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
float(d)
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    float(d)
TypeError: float() argument must be a string or a real number, not 'complex'
str(d)
'(79+5j)'
dic(d)
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    dic(d)
NameError: name 'dic' is not defined. Did you mean: 'dir'?
set(d)
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    set(d)
TypeError: 'complex' object is not iterable
l=[77,79,82,88,89]
int(l)
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    int(l)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'list'
float()l
SyntaxError: invalid syntax
float(l)
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    float(l)
TypeError: float() argument must be a string or a real number, not 'list'
complex(l)
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    complex(l)
TypeError: complex() first argument must be a string or a number, not 'list'
str(l)
'[77, 79, 82, 88, 89]'
tuple(l)
(77, 79, 82, 88, 89)
set(l)
{77, 79, 82, 88, 89}
dict(l)
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    dict(l)
TypeError: cannot convert dictionary update sequence element #0 to a sequence
t=(1,2,3,4,5,5,6,6)
int(t)
Traceback (most recent call last):
  File "<pyshell#50>", line 1, in <module>
    int(t)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'tuple'
float(t)
Traceback (most recent call last):
  File "<pyshell#51>", line 1, in <module>
    float(t)
TypeError: float() argument must be a string or a real number, not 'tuple'
complex(t)
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    complex(t)
TypeError: complex() first argument must be a string or a number, not 'tuple'
str(t)
'(1, 2, 3, 4, 5, 5, 6, 6)'
list(t)
[1, 2, 3, 4, 5, 5, 6, 6]
set(t)
{1, 2, 3, 4, 5, 6}
bool(t)
True
dict(t)
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    dict(t)
TypeError: cannot convert dictionary update sequence element #0 to a sequence
d={1:2,2:4,3:6,4:8,5:10}
int(d)
Traceback (most recent call last):
  File "<pyshell#59>", line 1, in <module>
    int(d)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'dict'
float(d)
Traceback (most recent call last):
  File "<pyshell#60>", line 1, in <module>
    float(d)
TypeError: float() argument must be a string or a real number, not 'dict'
list(d)
[1, 2, 3, 4, 5]
str(d)
'{1: 2, 2: 4, 3: 6, 4: 8, 5: 10}'
tuple(d)
(1, 2, 3, 4, 5)
set(d)
{1, 2, 3, 4, 5}
bool(d)
True
s={1,2,3,4,6,6}
set(s)
{1, 2, 3, 4, 6}
int(a)
79
int(s)
Traceback (most recent call last):
  File "<pyshell#69>", line 1, in <module>
    int(s)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'set'
float(s)
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    float(s)
TypeError: float() argument must be a string or a real number, not 'set'
complex(s)
Traceback (most recent call last):
  File "<pyshell#71>", line 1, in <module>
    complex(s)
TypeError: complex() first argument must be a string or a number, not 'set'
list(s)
[1, 2, 3, 4, 6]
tuple(s)
(1, 2, 3, 4, 6)
bool(s)
True
str(s)
'{1, 2, 3, 4, 6}'
bool(true)
Traceback (most recent call last):
  File "<pyshell#76>", line 1, in <module>
    bool(true)
NameError: name 'true' is not defined. Did you mean: 'True'?
bool(True)
True
bool(False)
False

============================================== RESTART: C:/Users/POOJITHA/Desktop/PFS 73/DAY 3/operators.py =============================================
Traceback (most recent call last):
  File "C:/Users/POOJITHA/Desktop/PFS 73/DAY 3/operators.py", line 4, in <module>
    ba
NameError: name 'ba' is not defined. Did you mean: 'a'?

============================================== RESTART: C:/Users/POOJITHA/Desktop/PFS 73/DAY 3/operators.py =============================================
a+b
30
a-b
-10
a*b
200
a/b
0.5
a//b
0
a%b
10
2**3
8
12**2
144
a
10
b
20

======================================== RESTART: C:/Users/POOJITHA/Desktop/PFS 73/DAY 3/comparison operators.py ========================================
Traceback (most recent call last):
  File "C:/Users/POOJITHA/Desktop/PFS 73/DAY 3/comparison operators.py", line 2, in <module>
    a<b
NameError: name 'a' is not defined

======================================== RESTART: C:/Users/POOJITHA/Desktop/PFS 73/DAY 3/comparison operators.py ========================================
a<b
a>b
a<=b
a>=b
a==b
a!=b
SyntaxError: multiple statements found while compiling a single statement
a<b
True
a>b
False
a<=b
True
a>=b
False
Falsea==b
Traceback (most recent call last):
  File "<pyshell#94>", line 1, in <module>
    Falsea==b
NameError: name 'Falsea' is not defined. Did you mean: 'False'?
a==b
False
a!=b
True
c=10
b=90
a=20
a=b=c=10
a
10
b
10
c
10
a,b,c=10,20,30
a
10
b
20
c
30
a,b,c=c,a,b
a
30
a,b,c=c,a,b #swapping values
a+=20
a
40
a-=24
a
16
a+=24 #a=a+24 16+24=40
a-=10 #a=40-10
a
30
a*=10 #a=30*10=300
a
300
a/=10 #a=300/10
a
30.0
a//=2
a
15.0
a**=2
a
225.0
a**=0.5
a
15.0
>>> # and or not
>>> a=10
>>> b=20
>>> a,b=b,a
>>> a
20
>>> b
10
>>> a%10 and a<30
0
>>> 
>>> a
20
>>> b
10
>>> a,b=b,a
>>> a
10
>>> b
20
>>> a%2==0 and a<20
True
>>> a=11
>>> a%2==0 and a<20
False
>>> a=31a%2==0 and a<20
SyntaxError: invalid decimal literal
>>> a=31
>>> 
>>> a%2==0 and a<20
False
>>> a%2==0 or a<20
False
>>> a=11
>>> a%2==0 or a<20
True
>>> not a%2==0
True
>>> not a%2!=0
False
