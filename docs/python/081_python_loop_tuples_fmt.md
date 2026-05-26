# Python - 循环元组

您可以使用 Python 的`for`循环结构遍历元组中的项目。可以使用元组作为迭代器或借助索引来完成遍历。

### 句法

Python元组给出了一个迭代器对象。要迭代元组，请使用`for`语句，如下所示 -

```
for obj in tuple:
   . . .
   . . .

```

### 实施例1

以下示例显示了一个简单的 Python `for`循环构造 -

```
tup1 = (25, 12, 10, -21, 10, 100)
for num in tup1:
   print (num, end = ' ')

```

它将产生以下`输出`-

```
25 12 10 -21 10 100

```

### 实施例2

要迭代元组中的项目，请获取整数“0”到“len-1”的`range`对象。

```
tup1 = (25, 12, 10, -21, 10, 100)
indices = range(len(tup1))
for i in indices:
   print ("tup1[{}]: ".format(i), tup1[i])

```

它将产生以下`输出`-

```
tup1[0]: 25
tup1 [1]: 12
tup1 [2]: 10
tup1 [3]: -21
tup1 [4]: 10
tup1 [5]: 100

```