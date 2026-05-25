# Prolog - 循环和决策

* * *

在本章中，我们将讨论 Prolog 中的循环和决策。

## 循环

循环语句用于多次执行代码块。一般来说，for、while、do-while 是编程语言（如 Java、C、C++）中的循环结构。

使用递归谓词逻辑多次执行代码块。其他一些语言中没有直接循环，但我们可以使用几种不同的技术来模拟循环。

### 程序

```
count_to_10(10) :- write(10),nl.
count_to_10(X) :-
   write(X),nl,
   Y is X + 1,
   count_to_10(Y).

```

### 输出

```
| ?- [loop].
compiling D:/TP Prolog/Sample_Codes/loop.pl for byte code...
D:/TP Prolog/Sample_Codes/loop.pl compiled, 4 lines read - 751 bytes written, 16 ms

(16 ms) yes
| ?- count_to_10(3).
3
4
5
6
7
8
9
10

true ?
yes
| ?-

```

现在创建一个采用最低和最高值的循环。因此，我们可以使用 Between() 来模拟循环。

### 程序

让我们看一个示例程序 -

```
count_down(L, H) :-
   between(L, H, Y),
   Z is H - Y,
   write(Z), nl.

count_up(L, H) :-
   between(L, H, Y),
   Z is L + Y,
   write(Z), nl.

```

### 输出

```
| ?- [loop].
compiling D:/TP Prolog/Sample_Codes/loop.pl for byte code...
D:/TP Prolog/Sample_Codes/loop.pl compiled, 14 lines read - 1700 bytes written, 16 ms

yes
| ?- count_down(12,17).
5

true ? ;
4

true ? ;
3

true ? ;
2

true ? ;
1

true ? ;
0

yes
| ?- count_up(5,12).
10

true ? ;
11

true ? ;
12

true ? ;
13

true ? ;
14

true ? ;
15

true ? ;
16

true ? ;
17

yes
| ?-

```

## 决策

决策语句是 If-Then-Else 语句。因此，当我们尝试匹配某些条件并执行某些任务时，我们会使用决策语句。基本用法如下 -

```
If <condition> is true, Then <do this>, Else 
```

在一些不同的编程语言中，有 If-Else 语句，但在 Prolog 中我们必须以其他方式定义语句。以下是 Prolog 中决策的示例。

### 程序

```
% If-Then-Else statement

gt(X,Y) :- X >= Y,write('X is greater or equal').
gt(X,Y) :- X < Y,write('X is smaller').

% If-Elif-Else statement

gte(X,Y) :- X > Y,write('X is greater').
gte(X,Y) :- X =:= Y,write('X and Y are same').
gte(X,Y) :- X < Y,write('X is smaller').

```

### 输出

```
| ?- [test].
compiling D:/TP Prolog/Sample_Codes/test.pl for byte code...
D:/TP Prolog/Sample_Codes/test.pl compiled, 3 lines read - 529 bytes written, 15 ms

yes
| ?- gt(10,100).
X is smaller

yes
| ?- gt(150,100).
X is greater or equal

true ?

yes
| ?- gte(10,20).
X is smaller

(15 ms) yes
| ?- gte(100,20).
X is greater

true ?

yes
| ?- gte(100,100).
X and Y are same

true ?

yes
| ?-

```