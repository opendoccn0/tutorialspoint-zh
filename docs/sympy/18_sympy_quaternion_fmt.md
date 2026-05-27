# SymPy - 四元数

在数学中，四元数系统是复数的扩展。每个四元数对象包含四个标量变量和四个维度，一个实数维度和三个虚数维度。

四元数由以下表达式表示 -
`q = a + bi + cj + dk`
其中 `a`、`b`、`c` 和 `d` 是实数，`i`、`j`、`k` 是四元数单位，使得 `i² = j² = k² = ijk`

`sympy.algebras.quaternion` 模块具有 `Quaternion` 类。

```python
>>> from sympy.algebras.quaternion import Quaternion
>>> q = Quaternion(2, 3, 1, 4)
>>> q
```

上面的代码片段给出了相当于下面表达式的输出 -
$2 + 3i + 1j + 4k$

四元数用于纯数学，也用于应用数学、计算机图形学、计算机视觉等。

```python
>>> from sympy import *
>>> x = Symbol('x')
>>> q1 = Quaternion(x**2, x**3, x)
>>> q1
```

上面的代码片段给出了相当于下面表达式的输出 -
$x^2 + x^3i + xj + 0k$

四元数对象也可以有虚数系数。

```python
>>> q2 = Quaternion(2, (3 + 2*I), x**2, 3.5*I)
>>> q2
```

上面的代码片段给出了相当于下面表达式的输出 -
$2 + (3 + 2i)i + x^2j + 3.5ik$

## 添加（）

`Quaternion` 类中提供的此方法执行两个 `Quaternion` 对象的加法。

```python
>>> q1 = Quaternion(1, 2, 3, 4)
>>> q2 = Quaternion(4, 3, 2, 1)
>>> q1.add(q2)
```

上面的代码片段给出了相当于下面表达式的输出 -
$5 + 5i + 5j + 5k$

可以在四元数对象中添加数字或符号。

```python
>>> q1 + 2
```

执行上述代码片段后获得以下输出 -
$3 + 2i + 3j + 4k$

```python
>>> q1 + x
```

执行上述代码片段后获得以下输出 -
$(x + 1) + 2i + 3j + 4k$

## 乘法（）

此方法执行两个四元数对象的乘法。

```python
>>> q1 = Quaternion(1, 2, 1, 2)
>>> q2 = Quaternion(2, 4, 3, 1)
>>> q1.mul(q2)
```

上面的代码片段给出了相当于下面表达式的输出 -
$(-11) + 3i + 11j + 7k$

## 逆（）

此方法返回四元数对象的逆。

```python
>>> q1.inverse()
```

上面的代码片段给出了相当于下面表达式的输出 -
$\frac{1}{10} + (-\frac{1}{5})i + (-\frac{1}{10})j + (-\frac{1}{5})k$

## 幂（）

此方法返回四元数对象的幂。

```python
>>> q1.pow(2)
```

执行上述代码片段后获得以下输出 -
$(-8) + 4i + 2j + 4k$

## 指数（）

此方法计算四元数对象的指数，即 $e^q$

```python
>>> q = Quaternion(1, 2, 4, 3)
>>> q.exp()
```

执行上述代码片段后获得以下输出 -
$e\cos(\sqrt{29}) + \frac{2\sqrt{29}e\sin(\sqrt{29})}{29}i + \frac{4\sqrt{29}e\sin(\sqrt{29})}{29}j + \frac{3\sqrt{29}e\sin(\sqrt{29})}{29}k$