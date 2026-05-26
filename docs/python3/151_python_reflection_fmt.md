# Python-反射

* * *

在面向对象编程中，反射是指提取有关正在使用的任何对象的信息的能力。您可以了解对象的类型、它是否是任何其他类的子类、它的属性是什么等等。Python 的标准库有许多反映对象不同属性的函数。反思有时也称为内省。

让我们回顾一下反射函数。

## `type()` 函数

这个功能我们已经使用过很多次了。它告诉您对象属于哪个类。

### 例子

以下语句打印不同内置数据类型对象的相应类

```python
print (type(10))
print (type(2.56))
print (type(2+3j))
print (type("Hello World"))
print (type([1,2,3]))
print (type({1:'one', 2:'two'}))
```

在这里，您将得到以下**输出**-

```text
<class 'int'>
<class 'float'>
<class 'complex'>
<class 'str'>
<class 'list'>
<class 'dict'>
```

让我们验证用户定义类的对象的类型 -

```python
class test:
   pass

obj = test()
print (type(obj))
```

它将产生以下**输出**-

```text
<class '__main__.test'>
```

## `isinstance()` 函数

这是 Python 中的另一个内置函数，用于确定对象是否是给定类的实例

### 句法

```python
isinstance(obj, class)
```

此函数始终返回一个布尔值，如果对象确实属于给定类，则返回 true，否则返回 false。

### 例子

以下语句返回 True -

```python
print (isinstance(10, int))
print (isinstance(2.56, float))
print (isinstance(2+3j, complex))
print (isinstance("Hello World", str))
```

相反，这些语句打印 False。

```python
print (isinstance([1,2,3], tuple))
print (isinstance({1:'one', 2:'two'}, set))
```

它将产生以下**输出**-

```text
True
True
True
True
False
False
```

您还可以使用用户定义的类执行检查

```python
class test:
   pass

obj = test()
print (isinstance(obj, test))
```

它将产生以下**输出**-

```text
True
```

在 Python 中，甚至类也是对象。所有类都是对象类的对象。可以通过以下代码验证 -

```python
class test:
   pass

print (isinstance(int, object))
print (isinstance(str, object))
print (isinstance(test, object))
```

以上所有打印语句都打印 True。

## `issubclass()` 函数

该函数检查一个类是否是另一个类的子类。与类相关，而不是它们的实例。

如前所述，所有 Python 类都是 `object` 类的子类。因此，以下打印语句的输出对于所有人来说都是 True。

```python
class test:
   pass

print (issubclass(int, object))
print (issubclass(str, object))
print (issubclass(test, object))
```

它将产生以下**输出**-

```text
True
True
True
```

## `callable()` 函数

如果一个对象调用某个进程，那么它就是可调用的。执行特定过程的Python函数是一个可调用对象。因此 `callable(function)` 返回 `True`。任何内置函数、用户定义函数或方法都是可调用的。内置数据类型（例如 `int`、`str` 等）的对象是不可调用的。

### 例子

```python
def test():
   pass

print (callable("Hello"))
print (callable(abs))
print (callable(list.clear([1,2])))
print (callable(test))
```

字符串对象不可调用。但`abs`是一个可调用的函数。`list`的`pop`方法是可调用的，但`clear()`实际上是对函数的调用，而不是函数对象，因此不是可调用的

它将产生以下**输出**-

```text
False
True
True
False
True
```

如果类实例具有 `__call__()` 方法，则该类实例是可调用的。在下面的示例中，`test` 类包含 `__call__()` 方法。因此，它的对象可以像我们调用函数一样使用。因此，具有 `__call__()` 函数的类的对象是可调用的。

```python
class test:
   def __init__(self):
      pass
   def __call__(self):
      print ("Hello")

obj = test()
obj()
print ("obj is callable?", callable(obj))
```

它将产生以下**输出**-

```text
Hello
obj is callable? True
```

## `getattr()` 函数

`getattr()` 内置函数检索对象的命名属性的值。

### 例子

```python
class test:
   def __init__(self):
      self.name = "Manav"

obj = test()
print (getattr(obj, "name"))
```

它将产生以下**输出**-

```text
Manav
```

## `setattr()` 函数

`setattr()` 内置函数向对象添加一个新属性并为其分配一个值。它还可以更改现有属性的值。

在下面的示例中，`test` 类的对象有一个属性 - `name`。我们使用 `setattr` 添加 `age` 属性并修改 `name` 属性的值。

```python
class test:
   def __init__(self):
      self.name = "Manav"

obj = test()
setattr(obj, "age", 20)
setattr(obj, "name", "Madhav")
print (obj.name, obj.age)
```

它将产生以下**输出**-

```text
Madhav 20
```

## `hasattr()` 函数

如果给定属性可用于对象参数，则此内置函数返回 `True`，否则返回 `false`。我们使用相同的 `test` 类并检查它是否具有特定属性。

```python
class test:
   def __init__(self):
      self.name = "Manav"

obj = test()
print (hasattr(obj, "age"))
print (hasattr(obj, "name"))
```

它将产生以下**输出**-

```text
False
True
```

## `dir()` 函数

如果他的内置函数在不带参数的情况下调用，则返回当前范围内的名称。如果将任何对象作为参数，它会返回给定对象的属性以及可从该对象访问的属性的列表。

*   **对于模块对象**- 函数返回模块的属性。
*   **对于类对象**- 函数返回其属性，并递归地返回其基类的属性。
*   **对于任何其他对象**- 它的属性，它的类的属性，以及它的类的基类的递归属性。

### 例子

```python
print ("dir(int):", dir(int))
```

它将产生以下**输出**-

```text
dir(int): ['__abs__', '__add__', '__and__', '__bool__', '__ceil__', '__class__', '__delattr__', '__dir__', '__divmod__', '__doc__', '__eq__', '__float__', '__floor__', '__floordiv__', '__format__', '__ge__', '__getattribute__', '__getnewargs__', '__getstate__', '__gt__', '__hash__', '__index__', '__init__', '__init_subclass__', '__int__', '__invert__', '__le__', '__lshift__', '__lt__', '__mod__', '__mul__', '__ne__', '__neg__', '__new__', '__or__', '__pos__', '__pow__', '__radd__', '__rand__', '__rdivmod__', '__reduce__', '__reduce_ex__', '__repr__', '__rfloordiv__', '__rlshift__', '__rmod__', '__rmul__', '__ror__', '__round__', '__rpow__', '__rrshift__', '__rshift__', '__rsub__', '__rtruediv__', '__rxor__', '__setattr__', '__sizeof__', '__str__', '__sub__', '__subclasshook__', '__truediv__', '__trunc__', '__xor__', 'as_integer_ratio', 'bit_count', 'bit_length', 'conjugate', 'denominator', 'from_bytes', 'imag', 'numerator', 'real', 'to_bytes']
```

### 例子

```python
print ("dir(dict):", dir(dict))
```

它将产生以下**输出**-

```text
dir(dict): ['__class__', '__class_getitem__', '__contains__', '__delattr__', '__delitem__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getitem__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__ior__', '__iter__', '__le__', '__len__', '__lt__', '__ne__', '__new__', '__or__', '__reduce__', '__reduce_ex__', '__repr__', '__reversed__', '__ror__', '__setattr__', '__setitem__', '__sizeof__', '__str__', '__subclasshook__', 'clear', 'copy', 'fromkeys', 'get', 'items', 'keys', 'pop', 'popitem', 'setdefault', 'update', 'values']
```

### 例子

```python
class test:
   def __init__(self):
      self.name = "Manav"

obj = test()
print ("dir(obj):", dir(obj))
```

它将产生以下**输出**-

```text
dir(obj): ['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'name']
```