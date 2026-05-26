# Python - 工具/实用程序

标准库附带了许多模块，这些模块既可以用作模块，也可以用作命令行实用程序。

## `dis` 模块

`dis` 模块是 Python 反汇编器。它将字节代码转换为稍微更适合人类消费的格式。

### 例子

```python
import dis
def sum():
   vara = 10
   varb = 20

   sum = vara + varb
   print ("vara + varb = %d" % sum)

# Call dis function for the function.
dis.dis(sum)
```

这将产生以下结果 -

```text
  3           0 LOAD_CONST               1 (10)
              2 STORE_FAST               0 (vara)

  4           4 LOAD_CONST               2 (20)
              6 STORE_FAST               1 (varb)

  6           8 LOAD_FAST                0 (vara)
             10 LOAD_FAST                1 (varb)
             12 BINARY_ADD
             14 STORE_FAST               2 (sum)

  7          16 LOAD_GLOBAL              0 (print)
             18 LOAD_CONST               3 ('vara + varb = %d')
             20 LOAD_FAST                2 (sum)
             22 BINARY_MODULO
             24 CALL_FUNCTION            1
             26 POP_TOP
             28 LOAD_CONST               0 (None)
             30 RETURN_VALUE
```

## `pdb` 模块

`pdb` 模块是标准的 Python 调试器。它基于 `bdb` 调试器框架。

您可以从命令行运行调试器（输入 `n` [或 `next`] 转到下一行并 `help` 获取可用命令的列表） -

### 例子

在尝试运行 `pdb.py` 之前，请将路径正确设置为 Python lib 目录。那么让我们尝试上面的例子 `sum.py` -

```text
$pdb.py sum.py
> /test/sum.py(3)<module>()
-> import dis
(Pdb) n
> /test/sum.py(5)<module>()
-> def sum():
(Pdb) n
>/test/sum.py(14)<module>()
-> dis.dis(sum)
(Pdb) n
  6           0 LOAD_CONST               1 (10)
              3 STORE_FAST               0 (vara)

  7           6 LOAD_CONST               2 (20)
              9 STORE_FAST               1 (varb)

  9          12 LOAD_FAST                0 (vara)
             15 LOAD_FAST                1 (varb)
             18 BINARY_ADD
             19 STORE_FAST               2 (sum)

  10         22 LOAD_CONST               3 ('vara + varb = %d')
             25 LOAD_FAST                2 (sum)
             28 BINARY_MODULO               
             29 PRINT_ITEM
             30 PRINT_NEWLINE            
             31 LOAD_CONST               0 (None)   
             34 RETURN_VALUE                         
--Return--
> /test/sum.py(14)<module>()->None
-v dis.dis(sum)
(Pdb) n
--Return--
> <string>(1)<module>()->None
(Pdb)
```

## `profile` 文件模块

`profile` 模块是标准的 Python 分析器。您可以从命令行运行探查器 -

### 例子

让我们尝试分析以下程序 -

```python
vara = 10
varb = 20
sum = vara + varb
print "vara + varb = %d" % sum
```

现在，尝试在此文件 `sum.py` 上运行 `cProfile.py`，如下所示 -

```text
$cProfile.py sum.py
vara + varb = 30
   4 function calls in 0.000 CPU seconds
   Ordered by: standard name
ncalls   tottime  percall  cumtime  percall filename:lineno
 1       0.000    0.000    0.000    0.000 <string>:1(<module>)
 1       0.000    0.000    0.000    0.000 sum.py:3(<module>)
 1       0.000    0.000    0.000    0.000 {execfile}
 1       0.000    0.000    0.000    0.000 {method ......}
```

## `tabnanny` 模块

`tabnanny` 模块检查 Python 源文件是否存在不明确的缩进。如果文件混合制表符和空格而导致缩进，无论您使用什么制表符大小，保姆都会抱怨。

### 例子

让我们尝试分析以下程序 -

```python
vara = 10
varb = 20

sum = vara + varb
print "vara + varb = %d" % sum
```

如果您使用 `tabnanny.py` 尝试正确的文件，那么它不会抱怨如下 -

```text
$tabnanny.py -v sum.py
'sum.py': Clean bill of health.
```