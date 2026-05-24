# Python - 访问设置项

* * *

由于 set 不是序列数据类型，因此无法单独访问其项目，因为它们没有位置索引（如列表或元组中）。设置项也没有可访问的键（如字典中那样）。只能使用**for**循环来遍历集合项。

### 实施例1

```
langs = {"C", "C++", "Java", "Python"}
for lang in langs:
   print (lang)

```

它将产生以下**输出**-

```
Python
C
C++
Java

```

### 实施例2

Python 的成员运算符可让您检查集合中某个项目是否可用。看一下下面的例子 -

```
langs = {"C", "C++", "Java", "Python"}
print ("PHP" in langs)
print ("Java" in langs)

```

它将产生以下**输出**-

```
False
True

```