Python 3.14.1 (tags/v3.14.1:57e0d17, Dec  2 2025, 14:05:07) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #tuple
>>> a=(2,3.5,"c",7+3j,True,False)
>>> print(a)
(2, 3.5, 'c', (7+3j), True, False)
>>> tyep(a)
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    tyep(a)
NameError: name 'tyep' is not defined
>>> type(a)
<class 'tuple'>
>>> len(a)
6
>>> a.index(True)
4
>>> a.count(3.5)
1
>>> 
>>> #sets{}
>>> a={2,5.7,"paul",4+5j,True,False}
>>> print(a)
{False, True, 2, (4+5j), 5.7, 'paul'}
>>> type(a)
<class 'set'>
>>> 
>>> 
>>> a={1,2,3,4,5,6,7}
>>> b={5,6,7}
>>> a.add(20)
>>> a
{1, 2, 3, 4, 5, 6, 7, 20}
>>> a.issubset(b)
False
>>> b.issubset(a)
True
>>> a={3,4,5,6,7,8}
>>> b={1,2,3,4,5,}
a.issuperset(b)
False
b.issuperset(a)
False
a={1,2,3,4,5,6,7}
b={5,6,7}
a.issuperset(b)
True
#union -Merging of two sets
a={1,2,3,4,5,6}
b={4,5,6,7,8}
a.union(b)
{1, 2, 3, 4, 5, 6, 7, 8}

#intersection
a={1,2,3,4,5,6,7}
b={5,6,7}
a.intersection(b)
{5, 6, 7}

#difference
#eliminates the same values
a={1,2,3,4,5,6,7}
b={6,7,8,9,10,11,12}
a.difference(b)
{1, 2, 3, 4, 5}
b.difference(a)
{8, 9, 10, 11, 12}

#update
a={8,9,10,11,12,13}
b={1,2,3,4,5,6,7}
a.update(b)
a
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}
b.update(a)
b
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}
#Intersection update
a={1,2,3,4,5}
b={3,4,5,6,7}
a.intersection_update(b)
a
{3, 4, 5}
a
{3, 4, 5}
b.intersection_update(a)

b
{3, 4, 5}
#difference update
a={2,3,4,5,6,7,8}
b={1,2,3,4,5,6,7,8,8}
a.difference_update(b)
a
set()
b.difference_update(a)
b
{1, 2, 3, 4, 5, 6, 7, 8}
a={2,3,4,5,6,7,8}
b={1,2,3,4,5,6,7,8,11,12}
a.difference_update(b)
a
set()
b.difference_update(a)
b
{1, 2, 3, 4, 5, 6, 7, 8, 11, 12}
a={3,4,5,6,7,8,9,10}
b={1,2,3,4,5,6,7,8,9}
a.difference_update(b)
a
{10}
b.difference_update(a)
b
{1, 2, 3, 4, 5, 6, 7, 8, 9}
#symetric difference
a={3,4,5,6,7,8}
b={1,2,3,4,5,6,7,8,9}
a.symmetric_difference(b)
{1, 2, 9}
b.symmetric_difference(a)
{1, 2, 9}
#symetric difference_update
a={10,20,30,40,50,60}
b={30,40,50,60,70,80}
a.symmetric_difference_update(b)
a
{80, 20, 70, 10}
b.symmetric_difference_update(a)
b
{50, 20, 40, 10, 60, 30}

a={2,3,4,5,6,7,8}
b={3,4,5,6,7,8,9}
a.pop()
2
a.remove(5)
a
{3, 4, 6, 7, 8}
#copy
a={1,2,3,4,5,6,7}

a.copy()
{1, 2, 3, 4, 5, 6, 7}
a.clear()
a
set()
b=set()
b.add(23)
b
{23}
a={2,3,4,5,6,7}
a.discard(6)
a
{2, 3, 4, 5, 7}
#disjoint
a={2,3,4}
b={1,2,3}
a.isdisjoint(a)
False
a={2,3,4,5}
b={6,7,8,9}
a.isdisjoint(b)
True
b.isdisjoint(a)
True
