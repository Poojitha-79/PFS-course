Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#membership operators
#str,list,tuple,set,dict
#in,not in
s='python programming'
'python 'in s
True
'z'in s
False
'y'in s # checks wether the word is in the given string or not and returns true or false as output
True
'y'not in s
False
l=[1,2,3,4]
3 in l
True
5 in l
False
2 not in l
False
s={11,12,13,14}
14 in s
True
15 not in s
True
t=(15,1,6,18)
1 in t
True
2 in t
False
d={1:10,2:20,3:30}
2 in d
True
10 in d
False
# in dict we have to take the keys not values
#identity operators
# in indentity operators we have 'is' and 'not is'
l=[1,2,3,4,5]
m=[1,2,3,4,5]
l==m # here both are having same list
True
l is m
False
#it gives false because they both have differnet id so indentity means it have same memory allocation
n=l
n
[1, 2, 3, 4, 5]
l==n
True
l is n
True
id(n)
1833714395008
id(l)
1833714395008
#here both are having same ids
id(l)
1833714395008
id(m)
1833714435520
# here they have different memory so they are not identitical
n.append(10) # if we change n the changes automaticlly reflects on the l because of same memory
n
[1, 2, 3, 4, 5, 10]
l
[1, 2, 3, 4, 5, 10]
l is not m
True
l is not n
False
# bit wise operators
# &,|,
# &,|,^,<<,>>,~
''''''
''
''' 1 -0001
2 -0010
3 -0011
4 -0100
5 -0101
6 -0110
7 -0111
8 -1000
9 -1001
10-1010
11-1011
12-1100
13-1101
14-1110
15-1111
&
00 01 10=0
11=1
2 - 0010
3 - 0011
----------
... 2 - 0010
... '''
' 1 -0001\n2 -0010\n3 -0011\n4 -0100\n5 -0101\n6 -0110\n7 -0111\n8 -1000\n9 -1001\n10-1010\n11-1011\n12-1100\n13-1101\n14-1110\n15-1111\n&\n00 01 10=0\n11=1\n2 - 0010\n3 - 0011\n----------\n2 - 0010\n'
>>> 2&3
2
>>> ''' |
... 00 =0
... 01 10 11 =1
... 7 - 0111
... 14- 1110
... ----------
... 6 - 1111'''
' |\n00 =0\n01 10 11 =1\n7 - 0111\n14- 1110\n----------\n6 - 1111'
>>> 7|14
15
>>> ''' ^
... 00 11=0
... 01 10=1
... 7 - 0111
... 14- 1110
... ----------
... 9 - 1001'''
' ^\n00 11=0\n01 10=1\n7 - 0111\n14- 1110\n----------\n9 - 1001'
>>> 7^14
9
>>> '''leftshift << means we have to add that many zeros to the number for ex: 2<<4 here we have to add 4 zero to that 2
... 2 -10
... 2 -100000
... so 2<<4 is 32'''
'leftshift << means we have to add that many zeros to the number for ex: 2<<4 here we have to add 4 zero to that 2\n2 -10\n2 -100000\nso 2<<4 is 32'
>>> 2<<4
32
>>> 32>>2
8
>>> '''right shift means we have to remove that many zeros from the given value'''
'right shift means we have to remove that many zeros from the given value'
>>> '''~ it gives output as negitive values + -1'''
'~ it gives output as negitive values + -1'
>>> ~1
-2
