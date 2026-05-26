# Python - 成员运算符

Python 中的成员资格运算符帮助我们确定某个项目是否存在于给定容器类型对象中，或者换句话说，某个项目是否是给定容器类型对象的成员。

Python 有两个成员运算符：`in` 和 `not in`。两者都返回布尔结果。`in` 运算符的结果与 `not in` 运算符的结果相反。

## 在字符串中使用成员运算符

您可以使用 `in` 运算符来检查较大字符串中是否存在子字符串、列表或元组中是否存在任何项目、或者列表或元组中是否包含子列表或子元组。

在下面的示例中，检查不同的子字符串是否属于字符串 `var="TutorialsPoint"`。Python 根据字符的 Unicode 值来区分字符。因此，“到”与“到”不同。另请注意，如果 `in` 运算符返回 `True`，则 `not in` 运算符的计算结果为 `False`。

```python
var = "TutorialsPoint"
a = "P"
b = "tor"
c = "in"
d = "To"
print (a, "in", var, ":", a in var)
print (b, "not in", var, ":", b not in var)
print (c, "in", var, ":", c in var)
print (d, "not in", var, ":", d not in var)
```

它将产生以下输出：

```output
P in TutorialsPoint : True
tor not in TutorialsPoint : False
in in TutorialsPoint : True
To not in TutorialsPoint : True
```

## 在列表和元组中使用成员运算符

您可以使用 `in`/`not in` 运算符来检查列表或元组中项目的成员资格。

```python
var = [10,20,30,40]
a = 20
b = 10
c = a-b
d = a/2
print (a, "in", var, ":", a in var)
print (b, "not in", var, ":", b not in var)
print (c, "in", var, ":", c in var)
print (d, "not in", var, ":", d not in var)
```

它将产生以下输出：

```output
20 in [10, 20, 30, 40] : True
10 not in [10, 20, 30, 40] : False
10 in [10, 20, 30, 40] : True
10.0 not in [10, 20, 30, 40] : False
```

在最后一种情况下，`d` 是一个浮点数，但它仍然与列表中带有 `10` （一个 `int` ）的 `True` 进行比较。即使给出了以二进制、八进制或十六进制等其他格式表示的数字，成员资格运算符也会判断它是否在序列内。

```python
>>>  0x14 in [10, 20, 30, 40]
True
```

但是，如果您尝试检查列表或元组中是否存在两个连续的数字，则 `in` 运算符将返回 `False`。如果列表/元组包含连续的数字作为序列本身，则返回 `True`。

```python
var = (10,20,30,40)
a = 10
b = 20
print ((a,b), "in", var, ":", (a,b) in var)
var = ((10,20),30,40)
a = 10
b = 20
print ((a,b), "in", var, ":", (a,b) in var)
```

它将产生以下输出：

```output
(10, 20) in (10, 20, 30, 40) : False
(10, 20) in ((10, 20), 30, 40) : True
```

## 在集合中使用成员运算符

Python 的成员运算符也可以很好地处理集合对象。

```python
var = {10,20,30,40}
a = 10
b = 20
print (b, "in", var, ":", b in var)
var = {(10,20),30,40}
a = 10
b = 20
print ((a,b), "in", var, ":", (a,b) in var)
```

它将产生以下输出：

```output
20 in {40, 10, 20, 30} : True
(10, 20) in {40, 30, (10, 20)} : True
```

## 在字典中使用成员运算符

允许对字典对象使用 `in` 和 `not in` 运算符。但是，Python 仅使用键的集合而不是值来检查成员资格。

```python
var = {1:10, 2:20, 3:30}
a = 2
b = 20
print (a, "in", var, ":", a in var)
print (b, "in", var, ":", b in var)
```

它将产生以下输出：

```output
2 in {1: 10, 2: 20, 3: 30} : True
20 in {1: 10, 2: 20, 3: 30} : False
```