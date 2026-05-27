# SymPy - 逻辑表达式

布尔函数在`sympy.basic.booleanarg`模块中定义。可以使用标准python运算符`&` (`And`)、`|`（或）、`~`（非）以及`>>`和`<<`。布尔表达式继承自SymPy核心模块中定义的`Basic`类。

## 布尔真函数

该函数相当于核心python中的`True`。它返回一个可由`S.true`检索的单例。

```python
>>> from sympy import * 
>>> x=sympify(true) 
>>> x, S.true
```

上面的代码片段给出了以下输出 -

（真实，真实）

## 布尔值False函数

同样，该函数相当于python中的Boolean False，可以通过`S.false`访问。

```python
>>> from sympy import * 
>>> x=sympify(false) 
>>> x, S.false
```

上面的代码片段给出了以下输出 -

（假，假）

## And功能

逻辑`And`函数计算其两个参数，如果其中一个参数为False，则返回False。该函数模拟`&`运算符。

```python
>>> from sympy import * 
>>> from sympy.logic.boolalg import And 
>>> x,y=symbols('x y') 
>>> x=True 
>>> y=True 
>>> And(x,y), x"&"y
```

上面的代码片段给出了以下输出 -

（真实，真实）

```python
>>> y=False 
>>> And(x,y), x"&"y
```

上面的代码片段给出了以下输出 -

（假，假）

## Or函数

此函数计算两个布尔参数，如果其中任何一个为True，则返回True。`|`操作员可以方便地模拟其Behave。

```python
>>> from sympy import * 
>>> from sympy.logic.boolalg import Or 
>>> x,y=symbols('x y') 
>>> x=True 
>>> y=False 
>>> Or(x,y), x|y
```

上面的代码片段给出了以下输出 -

（真实，真实）

```python
>>> x=False 
>>> y=False 
>>> Or(x,y), x|y
```

上面的代码片段给出了以下输出 -

（假，假）

## Not功能

逻辑非函数导致布尔参数取反。如果其参数为False，则返回True；如果为True，则返回False。`~`运算符执行与`Not`函数类似的操作。如下例所示 -

```python
>>> from sympy import * 
>>> from sympy.logic.boolalg import Or, And, Not 
>>> x,y=symbols('x y') 
>>> x=True 
>>> y=False 
>>> Not(x), Not(y)
```

上面的代码片段给出了以下输出 -

（假，真）

```python
>>> Not(And(x,y)), Not(Or(x,y))
```

上面的代码片段给出了以下输出 -

（真假）

## 异或函数

如果奇数个参数为True，其余为False，逻辑`Xor`（异或）函数返回True；如果偶数个参数为True，其余为False，则返回False。`^`运算符执行类似的操作。

```python
>>> from sympy import * 
>>> from sympy.logic.boolalg import Xor 
>>> x,y=symbols('x y') 
>>> x=True 
>>> y=False

>>> Xor(x,y), x^y
```

上面的代码片段给出了以下输出 -

（真实，真实）

```python
>>> a,b,c,d,e=symbols('a b c d e') 
>>> a,b,c,d,e=(True, False, True, True, False) 
>>> Xor(a,b,c,d,e)
```

上面的代码片段给出了以下输出 -

真的

在上面的例子中，三个（奇数）参数为True，因此`Xor`返回true。但是，如果True参数的数量是偶数，则会导致False，如下所示 -

```python
>>> a,b,c,d,e=(True, False, False, True, False) 
>>> Xor(a,b,c,d,e)
```

上面的代码片段给出了以下输出 -

错误的

## Nand函数

该函数执行逻辑NAND操作。它评估其参数，如果其中任何一个为False，则返回True；如果全部为True，则返回False。

```python
>>> from sympy import * 
>>> from sympy.logic.boolalg import Nand 
>>> a,b,c=symbols('a b c') 
>>> a,b,c=(True, False, True) 
>>> Nand(a,b,c), Nand(a,c)
```

上面的代码片段给出了以下输出 -

（真假）

## Nor功能

该函数执行逻辑或非运算。它评估其参数，如果其中任何一个为True，则返回False；如果全部为False，则返回True。

```python
>>> from sympy import * 
>>> from sympy.logic.boolalg import Nor 
>>> a,b,c=symbols('a b c') 
>>> a,b,c=(True, False, True) 
>>> Nor(a,b,c), Nor(a,c)
```

上面的代码片段给出了以下输出 -

（假，假）

请注意，即使SymPy为`Xor`提供`^`运算符，为`Not`提供`~`运算符，`|`为了方便起见，对于`Or`和`&`对于`And`函数，它们在python中的正常用法是作为位运算符。因此，如果操作数是整数，结果将会不同。

## Equivalent功能

该函数返回等价关系。当且仅当A和B均为True或均为False时，`Equivalent(A, B)`才为True。如果所有参数在逻辑上相等，则该函数返回True。否则返回False。

```python
>>> from sympy import * 
>>> from sympy.logic.boolalg import Equivalent 
>>> a,b,c=symbols('a b c') 
>>> a,b,c=(True, False, True) 
>>> Equivalent(a,b), Equivalent(a,c)
```

上面的代码片段给出了以下输出 -

（假，真）

## ITE功能

此函数充当编程语言中的If then else子句。`ITE(A, B, C)`计算并返回B的结果，如果A为true，则返回C的结果。所有参数必须为布尔值。

```python
>>> from sympy import * 
>>> from sympy.logic.boolalg import ITE 
>>> a,b,c=symbols('a b c') 
>>> a,b,c=(True, False, True) 
>>> ITE(a,b,c), ITE(a,c,b)
```

上面的代码片段给出了以下输出 -

（假，真）