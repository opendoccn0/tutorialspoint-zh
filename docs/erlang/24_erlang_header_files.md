# Erlang - 头文件

* * *

头文件就像任何其他编程语言中的包含文件。将模块拆分为不同的文件，然后将这些头文件访问到单独的程序中非常有用。要查看头文件的实际作用，让我们看一下之前的记录示例之一。

让我们首先创建一个名为**user.hrl**的文件并添加以下代码 -

```
-record(person, {name = "", id}).

```

现在在我们的主程序文件中，添加以下代码 -

## 例子

```
-module(helloworld). 
-export([start/0]). 
-include("user.hrl"). 

start() -> 
   P = #person{name = "John",id = 1}, 
   io:fwrite("~p~n",[P#person.id]), 
   io:fwrite("~p~n",[P#person.name]).

```

从上面的程序中可以看出，我们实际上只是包含了 user.hrl 文件，该文件会自动在其中插入**–record代码。**

如果执行上述程序，您将得到以下输出。

## 输出

```
1
“John”

```

您也可以对宏执行相同的操作，您可以在头文件中定义宏并在主文件中引用它。让我们看一个例子 -

让我们首先创建一个名为**user.hrl**的文件并添加以下代码 -

```
-define(macro1(X,Y),{X+Y}).

```

现在在我们的主程序文件中，添加以下代码 -

## 例子

```
-module(helloworld). 
-export([start/0]). 
-include("user.hrl"). 

start() -> 
   io:fwrite("~w",[?macro1(1,2)]).

```

如果执行上述程序，您将得到以下输出 -

## 输出

```
{3}

```