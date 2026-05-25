# Erlang - Atomics

* * *

Atomics是一个文字，一个有名字的常量。如果Atomics不以小写字母开头或者包含字母数字字符、下划线 (_) 或 @ 以外的其他字符，则Atomics将用单引号 (') 括起来。

以下程序是如何在 Erlang 中使用Atomics的示例。该程序声明了3个Atomics，分别是atom1、atom_1和'atom 1'。因此您可以看到声明Atomics的不同方式。

## 例子

[*现场演示*](http://tpcg.io/2nuKcA) *```
-module(helloworld). 
-export([start/0]). 

start() -> 
   io:fwrite(atom1), 
   io:fwrite("~n"), 
   io:fwrite(atom_1), 
   io:fwrite("~n"), 
   io:fwrite('atom 1'), 
   io:fwrite("~n").

```

上述程序的输出如下 -

## 输出

```
atom1
atom_1
atom 1

```

让我们看看 Erlang 中可用于处理Atomics的一些方法。

| 先生。 | 方法和说明 |
| 1 | [是Atomics](/erlang/erlang_is_atom.htm)该方法用于确定一个术语是否确实是一个Atomics。 |
| 2 | [Atomics到列表](/erlang/erlang_atom_to_list.htm)该方法用于将Atomics转换为列表。 |
| 3 | [列表到Atomics](/erlang/erlang_list_to_atom.htm)该方法用于将列表项转换为Atomics。 |
| 4 | [Atomics到二进制](/erlang/erlang_atom_to_binary.htm)该方法用于将Atomics转换为二进制值。 |
| 5 | [二进制到Atomics](/erlang/erlang_binary_to_atom.htm)该方法用于将二进制值转换为Atomics值。 |*