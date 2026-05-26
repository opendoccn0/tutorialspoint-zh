# Prolog - 剪切示例

在本节中，我们将看到 prolog 中的一些剪切示例。让我们考虑一下，我们想要找到两个元素中的最大值。所以我们将检查这两个条件。

*   如果 `X` > `Y`，则 `Max` := `X`
*   如果 `X` <= `Y`，则 `Max` := `Y`

现在从这两行中，我们可以了解到这两个陈述是互斥的，因此当一个为真时，另一个必定为假。在这种情况下我们可以使用剪切。那么让我们看看这个程序。

我们还可以定义一个谓词，在其中使用析取（OR 逻辑）来使用两种情况。因此，当第一个满足时，它不会检查第二个语句，否则，它将检查第二个语句。

## 程序

```
max(X,Y,X) :- X >= Y,!.
max(X,Y,Y) :- X < Y.

max_find(X,Y,Max) :- X >= Y,!, Max = X; Max = Y.
```

## 输出

```
| ?- [cut_example].
      1 1 Call: [cut_example] ?
compiling `D:/TP Prolog/Sample_Codes/cut_example.pl` for byte code...
`D:/TP Prolog/Sample_Codes/cut_example.pl` compiled, 3 lines read - 1195 bytes written, 43 ms
      1 1 Exit: [cut_example] ?
yes
{trace}
| ?- max(10,20,Max).
      1 1 Call: max(10,20,_23) ?
      2 2 Call: 10>=20 ?
      2 2 Fail: 10>=20 ?
      2 2 Call: 10<20 ?
      2 2 Exit: 10<20 ?
      1 1 Exit: max(10,20,20) ?
Max = 20

yes
{trace}
| ?- max_find(20,10,Max).
      1 1 Call: max_find(20,10,_23) ?
      2 2 Call: 20>=10 ?
      2 2 Exit: 20>=10 ?
      1 1 Exit: max_find(20,10,20) ?
Max = 20

yes
{trace}
| ?-
```

## 程序

让我们看另一个例子，我们将在其中使用列表。在此程序中，如果某个元素之前不存在于列表中，我们将尝试将其插入到列表中。如果列表之前有该元素，我们将简单地剪切它。对于成员资格检查也是如此，如果该项目位于头部，我们不应该进一步检查，因此将其剪掉，否则检查到尾部。

```
list_member(X,[X|_]) :- !.
list_member(X,[_|TAIL]) :- list_member(X,TAIL).

list_append(A,T,T) :- list_member(A,T),!.
list_append(A,T,[A|T]).
```

## 输出

```
| ?- [cut_example].
compiling `D:/TP Prolog/Sample_Codes/cut_example.pl` for byte code...
`D:/TP Prolog/Sample_Codes/cut_example.pl` compiled, 9 lines read - 1954 bytes written, 15 ms

yes
| ?- trace.
The debugger will first creep -- showing everything (trace)

yes
{trace}
| ?- list_append(a,[a,b,c,d,e], L).
      1 1 Call: list_append(a,[a,b,c,d,e],_33) ?
      2 2 Call: list_member(a,[a,b,c,d,e]) ?
      2 2 Exit: list_member(a,[a,b,c,d,e]) ?
      1 1 Exit: list_append(a,[a,b,c,d,e],[a,b,c,d,e]) ?

L = [a,b,c,d,e]

yes
{trace}
| ?- list_append(k,[a,b,c,d,e], L).
      1 1 Call: list_append(k,[a,b,c,d,e],_33) ?
      2 2 Call: list_member(k,[a,b,c,d,e]) ?
      3 3 Call: list_member(k,[b,c,d,e]) ?
      4 4 Call: list_member(k,[c,d,e]) ?
      5 5 Call: list_member(k,[d,e]) ?
      6 6 Call: list_member(k,[e]) ?
      7 7 Call: list_member(k,[]) ?
      7 7 Fail: list_member(k,[]) ?
      6 6 Fail: list_member(k,[e]) ?
      5 5 Fail: list_member(k,[d,e]) ?
      4 4 Fail: list_member(k,[c,d,e]) ?
      3 3 Fail: list_member(k,[b,c,d,e]) ?
      2 2 Fail: list_member(k,[a,b,c,d,e]) ?
      1 1 Exit: list_append(k,[a,b,c,d,e],[k,a,b,c,d,e]) ?

L = [k,a,b,c,d,e]

(16 ms) yes
{trace}
| ?-
```