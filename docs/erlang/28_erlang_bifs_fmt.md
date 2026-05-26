# Erlang-BIFS

BIF 是 Erlang 中内置的函数。他们通常执行在 Erlang 中无法编程的任务。例如，不可能将列表转换为元组或查找当前时间和日期。为了执行这样的操作，我们称之为 BIF。

让我们举一个如何使用 BIF 的例子 -

## 例子

[现场演示](http://tpcg.io/nDUyjC)
```erlang
-module(helloworld). 
-export([start/0]).

start() ->   
   io:fwrite("~p~n",[tuple_to_list({1,2,3})]), 
   io:fwrite("~p~n",[time()]).
```

关于上面的例子需要注意以下几点 -

*   在第一个示例中，我们使用名为`tuple_to_list`的 BIF将元组转换为列表。
*   在第二个 BIF 函数中，我们使用`time()`函数来输出系统时间。

上述程序的输出如下 -

## 输出

```text
[1,2,3]
{10,54,56}
```

让我们看看 Erlang 中更多可用的 BIF 函数。

| 编号 | BIF 功能及说明 |
| --- | --- |
| 1 | [`date()`](/erlang/erlang_date.htm) 该方法返回当前系统日期。 |
| 2 | [`byte_size()`](/erlang/erlang_byte_size.htm) 此方法返回 Bitstring 中包含的字节数。 |
| 3 | [`element()`](/erlang/erlang_element.htm) 该方法返回元组中的第 N 个元素。 |
| 4 | [`float()`](/erlang/erlang_bifs_float.htm) 此方法返回特定数字的浮点值。 |
| 5 | [`get()`](/erlang/erlang_bifs_get.htm) 该方法以列表形式返回进程字典。 |
| 6 | [`put()`](/erlang/erlang_bifs_put.htm) 该方法用于将`键、值`对放入流程字典中。 |
| 7 | [`localtime()`](/erlang/erlang_localtime.htm) 该方法用于给出系统中的本地日期和时间。 |
| 8 | [`memory()`](/erlang/erlang_memory.htm) 返回一个列表，其中包含有关 Erlang 模拟器动态分配的内存的信息。 |
| 9 | [`now()`](/erlang/erlang_now.htm) 此方法返回元组 `{MegaSecs, Secs, MicroSecs}`，它是自 1970 年 1 月 1 日 00:00 GMT 以来经过的时间。 |
| 10 | [`ports()`](/erlang/erlang_bifs_ports.htm) 返回本地节点上所有端口的列表 |
| 11 | [`processes()`](/erlang/erlang_bifs_processes.htm) 返回本地节点上当前存在的所有进程对应的进程标识符列表。 |
| 12 | [`universaltime()`](/erlang/erlang_universaltime.htm) 根据协调世界时 (UTC) 返回当前日期和时间。 |