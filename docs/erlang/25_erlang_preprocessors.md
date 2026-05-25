# Erlang - 预处理器

* * *

在编译 Erlang 模块之前，它会由 Erlang 预处理器自动处理。预处理器扩展源文件中可能存在的任何宏并插入任何必要的包含文件。

通常，您不需要查看预处理器的输出，但在特殊情况下（例如，调试错误的宏时），您可能需要保存预处理器的输出。**要查看模块some_module.erl**预处理的结果，请输入 OS shell 命令。

```
erlc -P some_module.erl

```

例如，假设我们有以下代码文件 -

## 例子

```
-module(helloworld). 
-export([start/0]). 
-include("user.hrl"). 

start() -> 
   io:fwrite("~w",[?macro1(1,2)]).

```

如果我们从命令行执行以下命令 -

```
erlc –P helloworld.erl

```

将生成一个名为**helloworld.P**的文件。如果打开此文件，您会发现以下内容，这是预处理器将编译的内容。

```
-file("helloworld.erl", 1). -module(helloworld).

-export([start/0]).
-file("user.hrl", 1).
-file("helloworld.erl", 3).

start() ->
   io:fwrite("~w", [{1 + 2}]).

```