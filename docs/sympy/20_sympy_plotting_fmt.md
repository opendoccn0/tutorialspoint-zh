# SymPy - 绘图

---

SymPy 使用 `Matplotlib` 库作为后端来渲染数学函数的 2-D 和 3-D 图。确保 Matplotlib 在当前的 Python 安装中可用。如果没有，请使用以下命令安装相同的 -
```bash
pip install matplotlib
```

绘图支持在 `sympy.plotting` 模块中定义。绘图模块中存在以下功能 -
*   `plot` - 二维线图
*   `plot3d` - 3D 线图
*   `plot_parametric` - 2D 参数图
*   `plot3d_parametric` - 3D 参数图

`plot()` 函数返回 `Plot` 类的实例。绘图可能有一个或多个 SymPy 表达式。虽然它能够使用 `Matplotlib` 作为后端，但也可以使用其他后端，例如 `texplot`、`pyglet` 或 Google 图表 API。
```python
plot(expr, range, kwargs)
```
其中 `expr` 是任何有效的 `SymPy` 表达式。如果没有提及，范围使用默认值 `(-10, 10)`。

以下示例绘制了范围 `(-10,10)` 中每个值的 `x**2` 值 -
```python
>>> from sympy.plotting import plot 
>>> from sympy import * 
>>> x=Symbol('x') 
>>> plot(x**2, line_color='red')
```
![范围元组](img/e0ba79425bf27136d980196ee3506aec.png)

## 绘图功能

要为同一范围绘制多个图，请在范围元组之前给出多个表达式。
```python
>>> plot( sin(x),cos(x), (x, -pi, pi))
```
![单独范围](img/48bf89e2d4566a5f7a9295a0c7b09e99.png)

您还可以为每个表达式指定单独的范围。
```python
plot((expr1, range1), (expr2, range2))
```
下图绘制了不同范围内的 `sin(x)` 和 `cos(x)`。
```python
>>> plot( (sin(x),(x, -2*pi, 2*pi)),(cos(x), (x, -pi, pi)))
```
![绘图功能](img/e6ef016ef36b3ef46b5678d2b6a48e62.png)

以下可选关键字参数可以在 `plot()` 函数中指定。
*   `line_color` - 指定绘图线的颜色。
*   `title` - 显示为标题的字符串
*   `xlabel` - 要显示为 X 轴标签的字符串
*   `ylabel` - 要显示为 y 轴标签的字符串

```python
>>> plot( (sin(x),(x, -2*pi, 2*pi)),(cos(x), (x, -pi, pi)), line_color='red', title='SymPy plot example')
```
![三维图](img/4bbf06d93121ed18eb703490005af52f.png)

## plot3d() 函数

`plot3d()` 函数渲染三维图。
```python
plot3d(expr, xrange, yrange, kwargs)
```
以下示例绘制了 3D 曲面图 -
```python
>>> from sympy.plotting import plot3d 
>>> x,y=symbols('x y') 
>>> plot3d(x*y, (x, -10,10), (y, -10,10))
```
![二维图](img/549f9691285584d819347c172be3aee8.png)

与 2D 绘图一样，三维绘图也可以有多个绘图，每个绘图具有不同的范围。
```python
>>> plot3d(x*y, x/y, (x, -5, 5), (y, -5, 5))
```
![3 维参数线图](img/e82f19d5578fa33ffc9a08f548e9f15d.png)

## plot3d_parametric_line() 函数

`plot3d_parametric_line()` 函数渲染 3 维参数线图。
```python
>>> from sympy.plotting import plot3d_parametric_line 
>>> plot3d_parametric_line(cos(x), sin(x), x, (x, -5, 5))
```
![参数曲面图](img/c6cc9fd2fe84cfe738d566467376656c.png)

## plot3d_parametric_surface() 函数

要绘制参数曲面图，请使用 `plot3d_parametric_surface()` 函数。
```python
plot3d_parametric_surface(xexpr, yexpr, zexpr, rangex, rangey, kwargs)

>>> from sympy.plotting import plot3d_parametric_surface 
>>> plot3d_parametric_surface(cos(x+y), sin(x-y), x-y, (x, -5, 5), (y, -5, 5))
```
![绘制 3D 参数化曲面函数](img/3cb2f46f2add7fb5911297ccb136a73a.png)