# 调试线程应用程序

在本章中，我们将学习如何调试线程应用程序。我们还将了解调试的重要性。

## 什么是调试？

在计算机编程中，调试是发现并消除计算机程序中的缺陷、错误和异常的过程。这个过程在代码编写完成后就开始，并在代码与其他编程单元组合形成软件产品时继续在连续的阶段中进行。调试是软件测试过程的一部分，是整个软件开发生命周期不可或缺的一部分。

## Python调试器

Python 调试器或`pdb`是 Python 标准库的一部分。它是一个很好的后备工具，可以追踪难以发现的错误，并允许我们快速可靠地修复错误代码。以下是`pdb`调试器的两个最重要的任务：

*   它允许我们在运行时检查变量的值。
*   我们还可以单步执行代码并设置断点。

我们可以通过以下两种方式使用 `pdb`：

*   通过命令行；这也称为事后调试。
*   通过交互运行 `pdb`。

### 使用 pdb

为了使用 Python 调试器，我们需要在要中断调试器的位置使用以下代码：

```python
import pdb;
pdb.set_trace()
```

考虑使用以下命令通过命令行使用 `pdb`。

*   `h`（帮助）
*   `d`（下）
*   `u`（上）
*   `b`（休息）
*   `cl`（清除）
*   `l`（列表）
*   `n`（下一个）
*   `c`（继续）
*   `s`（步长）
*   `r`（返回）
*   `b`（休息）

以下是 Python 调试器的 `h(help)` 命令的演示：

```python
import pdb

pdb.set_trace()
--Call--
>d:\programdata\lib\site-packages\ipython\core\displayhook.py(247)__call__()
-> def __call__(self, result = None):
(Pdb) h

Documented commands (type help <topic>):
========================================
EOF   c         d       h        list     q       rv      undisplay
a     cl        debug   help     ll       quit    s       unt
alias clear     disable ignore   longlist r       source  until
args  commands  display interact n        restart step    up
b     condition down    j        next     return  tbreak  w
break cont      enable  jump     p        retval  u       whatis
bt    continue  exit    l        pp       run     unalias where

Miscellaneous help topics:
==========================
exec pdb
```

### 例子

使用 Python 调试器时，我们可以使用以下几行在脚本中的任意位置设置断点：

```python
import pdb;
pdb.set_trace()
```

设置断点后，我们就可以正常运行脚本了。该脚本将执行到某个点；直到设置一条线。考虑以下示例，我们将通过在脚本中的各个位置使用上述行来运行脚本：

```python
import pdb;
a = "aaa"
pdb.set_trace()
b = "bbb"
c = "ccc"
final = a + b + c
print (final)
```

当上面的脚本运行时，它将执行程序直到 `a = "aaa"`，我们可以在下面的输出中检查这一点。

### 输出

```python
--Return--
> <ipython-input-7-8a7d1b5cc854>(3)<module>()->None
-> pdb.set_trace()
(Pdb) p a
'aaa'
(Pdb) p b
*** NameError: name 'b' is not defined
(Pdb) p c
*** NameError: name 'c' is not defined
```

在 `pdb` 中使用命令 `p(print)` 后，该脚本仅打印 `'aaa'`。接下来会出现错误，因为我们已将断点设置到 `a = "aaa"`。

同样，我们可以通过更改断点来运行脚本并查看输出的差异：

```python
import pdb
a = "aaa"
b = "bbb"
c = "ccc"
pdb.set_trace()
final = a + b + c
print (final)
```

### 输出

```python
--Return--
> <ipython-input-9-a59ef5caf723>(5)<module>()->None
-> pdb.set_trace()
(Pdb) p a
'aaa'
(Pdb) p b
'bbb'
(Pdb) p c
'ccc'
(Pdb) p final
*** NameError: name 'final' is not defined
(Pdb) exit
```

在下面的脚本中，我们在程序的最后一行设置断点：

```python
import pdb
a = "aaa"
b = "bbb"
c = "ccc"
final = a + b + c
pdb.set_trace()
print (final)
```

输出如下：

```python
--Return--
> <ipython-input-11-8019b029997d>(6)<module>()->None
-> pdb.set_trace()
(Pdb) p a
'aaa'
(Pdb) p b
'bbb'
(Pdb) p c
'ccc'
(Pdb) p final
'aaabbbccc'
(Pdb)
```