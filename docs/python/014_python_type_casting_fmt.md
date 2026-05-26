# Python - 类型转换

在制造中，铸造是将液化或熔融金属倒入模具中并使其冷却以获得所需形状的过程。在编程中，转换是指将一种类型的对象转换为另一种类型的对象。在这里，我们将学习Python中的类型转换。

## Python 类型转换

Python 中有不同的数据类型，例如数字、序列、映射等。可能存在这样的情况：您拥有一种类型的可用数据，但您想以另一种形式使用它。例如，用户输入了一个字符串，但您想将其用作数字。Python 的类型转换机制可以让你做到这一点。

> Python 类型转换是将一种数据类型的文字转换为另一种数据类型的过程。Python 支持两种类型的转换 - `隐式`和`显式`。

## Python 隐式转换

当任何语言编译器/解释器自动将一种类型的对象转换为另一种类型时，称为自动或`隐式转换`。Python 是一种强类型语言。它不允许不相关数据类型之间的自动类型转换。例如，字符串不能转换为任何数字类型。但是，整数可以转换为浮点数。其他语言（例如 JavaScript）是弱类型语言，其中整数被强制转换为字符串以进行连接。

请注意，每种数据类型的内存要求不同。例如， Python 中的`整数`对象占用 4 个字节的内存，而`浮点`对象由于其小数部分而需要 8 个字节。因此，Python 解释器不会自动将`float`转换为`int`，因为这会导致数据丢失。另一方面，通过将其小数部分设置为 0，可以轻松地将`int`转换为`float`。

当对`int`和`float`操作数进行任何算术运算时，会发生隐式`int`到`float`转换。

假设我们有一个`int`和一个`float`变量

```python
<<< a=10   # int object
<<< b=10.5 # float object
```

为了执行加法，10 - 整数对象升级为 10.0。它是一个浮点数，但等同于它之前的数值。现在我们可以执行两个浮点数的加法。

```python
<<< c=a+b
<<< print (c)
20.5
```

在隐式类型转换中，具有较小字节大小的 Python 对象将被升级以匹配操作中其他对象的较大字节大小。例如，布尔对象首先升级为 int，然后升级为 float，然后再与浮点对象相加。在下面的示例中，我们尝试在浮点数中添加一个布尔对象，请注意，True 等于 1，False 等于 0。

```python
a=True;
b=10.5;
c=a+b;

print (c);
```

这将产生以下结果：

```
11.5
```

## Python 显式转换

尽管自动或隐式转换仅限于`int`到`float`转换，但您可以使用 Python 的内置函数 `int()`、`float()` 和 `str()` 来执行显式转换，例如字符串到整数。

## Python int() 函数

Python 的内置`int()`函数将整数文字转换为整数对象，将浮点数转换为整数，如果字符串本身具有有效的整数文字表示，则将字符串转换为整数。

使用`int()`以 int 对象作为参数相当于直接声明`int`对象。

```python
<<< a = int(10)
<<< a
```

与 - 相同

```python
<<< a = 10
<<< a

<<< type(a)
<class 'int'>
```

如果`int()`函数的参数是浮点对象或浮点表达式，则它返回 int 对象。例如 -

```python
<<< a = int(10.5) #converts a float object to int
<<< a

<<< a = int(2*3.14) #expression results float, is converted to int
<<< a

<<< type(a)
<class 'int'>
```

如果将布尔对象作为参数给出，则 `int()` 函数还会返回整数 1。

```python
<<< a=int(True)
<<< a

<<< type(a)
<class 'int'>
```

### 字符串到整数

`int()`函数从字符串对象返回一个整数，前提是它包含有效的整数表示形式。

```python
<<< a = int("100")
<<< a

<<< type(a)
<class 'int'>
<<< a = ("10"+"01")
<<< a = int("10"+"01")
<<< a

<<< type(a)
<class 'int'>
```

但是，如果字符串包含非整数表示形式，Python 会引发 `ValueError`。

```python
<<< a = int("10.5")
Traceback (most recent call last):
   File "<stdin>", line 1, in <module>
ValueError: invalid literal for int() with base 10: '10.5'
<<< a = int("Hello World")
Traceback (most recent call last):
   File "<stdin>", line 1, in <module>
ValueError: invalid literal for int() with base 10: 'Hello World'
```

`int()`函数还从二进制、八进制和十六进制字符串返回整数。为此，该函数需要一个基本参数，该参数必须分别为 2、8 或 16。该字符串应具有有效的二进制/八进制/十六进制表示形式。

### 二进制字符串到整数

该字符串应仅由 1 和 0 组成，基数应为 2。

```python
<<< a = int("110011", 2)
<<< a
```

二进制数 110011 的十进制等效值是 51。

### 八进制字符串到整数

该字符串只能包含 0 到 7 位数字，基数应为 8。

```python
<<< a = int("20", 8)
<<< a
```

八进制 20 的十进制等效值是 16。

### 十六进制字符串到整数

该字符串应仅包含十六进制符号，即 0-9 和 A、B、C、D、E 或 F。基数应为 16。

```python
<<< a = int("2A9", 16)
<<< a
```

十六进制 2A9 的十进制等效值是 681。您可以使用 Windows、Ubuntu 或智能手机中的计算器应用程序轻松验证这些转换。

以下是将数字、浮点数和字符串转换为整数数据类型的示例：

```python
a = int(1)     # a will be 1
b = int(2.2)   # b will be 2
c = int("3")   # c will be 3

print (a)
print (b)
print (c)
```

这会产生以下结果 -

```
1
2
3
```

## Python float() 函数

`float()`是 Python 中的内置函数。如果参数是浮点文字、整数或具有有效浮点表示的字符串，则它返回浮点对象。

使用 `float()` 并以 float 对象作为参数相当于直接声明 float 对象

```python
<<< a = float(9.99)
<<< a
9.99
<<< type(a)
<class 'float'>
```

与 - 相同

```python
<<< a = 9.99
<<< a
9.99
<<< type(a)
<class 'float'>
```

如果`float()`函数的参数是整数，则返回值是浮点数，小数部分设置为 0。

```python
<<< a = float(100)
<<< a
100.0
<<< type(a)
<class 'float'>
```

如果字符串包含有效的浮点数，`float()` 函数会从字符串返回 float 对象，否则会引发 `ValueError`。

```python
<<< a = float("9.99")
<<< a
9.99
<<< type(a)
<class 'float'>
<<< a = float("1,234.50")
Traceback (most recent call last):
   File "<stdin>", line 1, in <module>
ValueError: could not convert string to float: '1,234.50'
```

这里出现 `ValueError` 的原因是字符串中存在逗号。

为了字符串到浮点转换的目的，浮点的科学表示法也被认为是有效的。

```python
<<< a = float("1.00E4")
<<< a
10000.0
<<< type(a)
<class 'float'>
<<< a = float("1.00E-4")
<<< a
0.0001
<<< type(a)
<class 'float'>
```

以下是将数字、浮点数和字符串转换为浮点数据类型的示例：

```python
a = float(1)     # a will be 1.0
b = float(2.2)   # b will be 2.2
c = float("3.3") # c will be 3.3

print (a)
print (b)
print (c)
```

这会产生以下结果 -

```
1.0
2.2
3.3
```

## Python str() 函数

我们看到了 Python 如何从相应的字符串表示中获取整数或浮点数。`str()`函数的作用相反。它用引号 (') 括住整数或浮点对象以返回 str 对象。`str()`函数返回任何 Python 对象的字符串表示形式。在本节中，我们将看到 Python 中`str()`函数的不同示例。

`str()` 函数有三个参数。第一个必需参数（或参数）是我们想要其字符串表示形式的对象。其他两个运算符（编码和错误）是可选的。

我们将在 Python 控制台中执行 `str()` 函数，以轻松验证返回的对象是否是一个带有引号 (') 的字符串。

### 整数转字符串

您可以将任何整数转换为字符串，如下所示：

```python
<<< a = str(10)
<<< a
'10'
<<< type(a)
<class 'str'>
```

### 浮点到字符串

`str()` 函数将具有浮点数表示法、以小数点分隔整数和小数部分的标准表示法以及科学表示法的浮点对象转换为字符串对象。

```python
<<< a=str(11.10)
<<< a
'11.1'
<<< type(a)
<class 'str'>
<<< a = str(2/5)
<<< a
'0.4'
<<< type(a)
<class 'str'>
```

在第二种情况下，除法表达式作为 `str()` 函数的参数给出。请注意，首先计算表达式，然后将结果转换为字符串。

使用 E 或 e 以及正幂或负幂的科学记数法中的浮点数通过 `str()` 函数转换为字符串。

```python
<<< a=str(10E4)
<<< a
'100000.0'
<<< type(a)
<class 'str'>
<<< a=str(1.23e-4)
<<< a
'0.000123'
<<< type(a)
<class 'str'>
```

当布尔常量作为参数输入时，它会被 (') 包围，因此 True 变为 'True'。List 和 Tuple 对象也可以作为 `str()` 函数的参数。结果字符串是由 (') 包围的列表/元组。

```python
<<< a=str('True')
<<< a
'True'
<<< a=str([1,2,3])
<<< a
'[1, 2, 3]'
<<< a=str((1,2,3))
<<< a
'(1, 2, 3)'
<<< a=str({1:100, 2:200, 3:300})
<<< a
'{1: 100, 2: 200, 3: 300}'
```

以下是将数字、浮点数和字符串转换为字符串数据类型的示例：

```python
a = str(1)     # a will be "1"
b = str(2.2)   # b will be "2.2"
c = str("3.3") # c will be "3.3"

print (a)
print (b)
print (c)
```

这会产生以下结果 -

```
1
2.2
3.3
```

## 序列类型的转换

List、Tuple 和 String 是 Python 的序列类型。它们是有序或索引的项目集合。

可以使用`list()`函数将字符串和元组转换为列表对象。类似地，`tuple()`函数将字符串或列表转换为元组。

我们将为这三种序列类型中的每一种选择一个对象并研究它们的相互转换。

```python
<<< a=[1,2,3,4,5]   # List Object
<<< b=(1,2,3,4,5)   # Tupple Object
<<< c="Hello"       # String Object

### list() separates each character in the string and builds the list
<<< obj=list(c)
<<< obj
['H', 'e', 'l', 'l', 'o']

### The parentheses of tuple are replaced by square brackets
<<< obj=list(b)
<<< obj
[1, 2, 3, 4, 5]

### tuple() separates each character from string and builds a tuple of characters
<<< obj=tuple(c)
<<< obj
('H', 'e', 'l', 'l', 'o')

### square brackets of list are replaced by parentheses.
<<< obj=tuple(a)
<<< obj
(1, 2, 3, 4, 5)

### str() function puts the list and tuple inside the quote symbols.
<<< obj=str(a)
<<< obj
'[1, 2, 3, 4, 5]'

<<< obj=str(b)
<<< obj
'(1, 2, 3, 4, 5)'
```

因此，Python 的显式类型转换功能允许借助其内置函数将一种数据类型转换为另一种数据类型。

## 数据类型转换函数

有几个内置函数可以执行从一种数据类型到另一种数据类型的转换。这些函数返回一个表示转换值的新对象。

| 序号 | 功能说明 |
| :--- | :--- |
| 1 | `int(x [,基数])` 将 x 转换为整数。如果 x 是字符串，则 base 指定基数。 |
| 2 | `长（x [，基数] ）` 将 x 转换为长整数。如果 x 是字符串，则 base 指定基数。 |
| 3 | `浮动（x）` 将 x 转换为浮点数。 |
| 4 | `复杂（真实[，图像]）` 创建一个复数。 |
| 5 | `str(x)` 将对象 x 转换为字符串表示形式。 |
| 6 | `代表（x）` 将对象 x 转换为表达式字符串。 |
| 7 | `评估（字符串）` 计算字符串并返回一个对象。 |
| 8 | `元组` 将 s 转换为元组。 |
| 9 | `清单` 将 s 转换为列表。 |
| 10 | `套）` 将 s 转换为集合。 |
| 11 | `字典（d）` 创建字典。d 必须是（键，值）元组序列。 |
| 12 | `冻结集` 将 s 转换为冻结集。 |
| 13 | `chr(x)` 将整数转换为字符。 |
| 14 | `联合国人权事务高级专员办事处(x)` 将整数转换为 Unicode 字符。 |
| 15 | `阶数(x)` 将单个字符转换为其整数值。 |
| 16 | `十六进制(x)` 将整数转换为十六进制字符串。 |
| 17 | `八月(x)` 将整数转换为八进制字符串。 |