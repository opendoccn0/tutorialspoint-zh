# SymPy - 安装

* * *

SymPy 有一个重要的必备库，名为**mpmath**。它是一个用于任意精度的实际复杂浮点运算的 Python 库。但是，当安装 SymPy 时，Python 的包安装程序 PIP 会自动安装它，如下所示 -

```
pip install sympy

```

其他 Python 发行版，例如 Anaconda、Enthought Canopy 等，可能已经捆绑了 SymPy。要进行验证，您可以在 Python 提示符中键入以下内容 -

```
>>> import sympy
>>> sympy.__version__

```

您将得到以下输出作为当前版本的 sympy -

**‘1.5.1’**

SymPy 包的源代码可在[https://github.com/sympy/sympy](https://github.com/sympy/sympy)获取。