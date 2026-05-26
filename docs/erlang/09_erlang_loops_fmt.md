# Erlang - 循环

Erlang 是一种函数式编程语言，关于所有函数式编程语言需要记住的是它们不提供任何循环结构。相反，函数式编程依赖于一个称为递归的概念。

## while 语句实现

由于 Erlang 中没有直接的 `while` 语句可用，因此必须使用 Erlang 中可用的递归技术来执行 `while` 语句实现。

我们将尝试遵循与其他编程语言相同的 `while` 循环实现。以下是将遵循的一般流程。

![while 语句实现](img/8aee6c840afaa2938544d1b463edf1ec.png)

让我们看一个例子，了解如何使用递归在 Erlang 中实现 `while` 循环。

### 例子

[现场演示](http://tpcg.io/vkvDB9)

```erlang
-module(helloworld). 
-export([while/1,while/2, start/0]). 

while(L) -> while(L,0). 
while([], Acc) -> Acc;

while([_|T], Acc) ->
   io:fwrite("~w~n",[Acc]), 
   while(T,Acc+1). 

start() -> 
   X = [1,2,3,4], 
   while(X).
```

上述程序需要注意以下要点 -

*   定义一个名为 `while` 的递归函数，它将模拟 `while` 循环的实现。
*   将变量 `X` 中定义的值列表输入到我们的 `while` 函数中作为示例。
*   `while` 函数获取每个列表值并将中间值存储在变量 `Acc` 中。
*   然后为列表中的每个值递归调用 `while` 循环。

上述代码的输出将是 -

### 输出

```
0
1
2
3
```

## for 语句实现

由于 Erlang 中没有直接的 `for` 语句，因此必须使用 Erlang 中的递归技术来执行 `for` 语句实现。

我们将尝试遵循与其他编程语言相同的 `for` 循环实现。以下是应遵守的一般流程。

![对于声明](img/ecb17eaacd49fd7807c4db29c40cfeb6.png)

让我们看一个例子，了解如何使用递归在 Erlang 中实现 `for` 循环。

### 例子

[现场演示](http://tpcg.io/ewz1pg)

```erlang
-module(helloworld). 
-export([for/2,start/0]). 

for(0,_) -> 
   []; 

for(N,Term) when N > 0 -> 
   io:fwrite("Hello~n"), 
   [Term|for(N-1,Term)]. 

start() -> 
   for(5,1).
```

上述程序需要注意以下要点 -

*   我们正在定义一个递归函数来模拟 `for` 循环的实现。
*   我们在 `for` 函数中使用一个防护来确保 `N` 的值或限制是正值。
*   我们通过在每次递归时减少 `N` 的值来递归调用 `for` 函数。

上述代码的输出将是 -

### 输出

```
Hello
Hello
Hello
Hello
Hello
```