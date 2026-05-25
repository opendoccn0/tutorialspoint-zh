# 信号基本类型

* * *

以下是一些基本信号：

### 单位阶跃函数

单位阶跃函数用 u(t) 表示。其定义为 u(t) = $\left\{\begin{matrix}1 & t \geqslant 0\\ 0 & t<0 \end{matrix}\right.$

![单位阶跃函数](img/8c727b041be81cc7f8ae8c48cbef809d.png)

*   它被用作最佳测试信号。
*   单位阶跃函数下的面积是单位。

### 单位脉冲函数

脉冲函数用δ(t)表示。定义为 δ(t) = $\left\{\begin{matrix}1 & t = 0\\ 0 & t\neq 0 \end{matrix}\right.$

![单位脉冲函数](img/b2b9bfcf590f88ded5e0471b53c6cf3d.png)

$$ \int_{-\infty}^{\infty} δ(t)dt=u (t)$$

$$ \delta(t) = {du(t) \over dt } $$

### 斜坡信号

斜坡信号用 r(t) 表示，定义为 r(t) = $\left\{\begin {matrix}t & t\geqslant 0\\ 0 & t < 0 \end{matrix}\right 。$

![斜坡信号](img/7efe10ba2580fac3af566d294413960e.png)

$$ \int u(t) = \int 1 = t = r(t) $$

$$ u(t) = {dr(t) \over dt} $$

单位坡道下的面积是统一的。

### 抛物线信号

抛物线信号可以定义为 x(t) = $\left\{\begin{matrix} t^2/2 & t \geqslant 0\\ 0 & t < 0 \end{matrix}\right.$

![抛物线信号](img/bd7eb878befeb68582236c4b02706bed.png)

$$\iint u(t)dt = \int r(t)dt = \int t dt = {t^2 \over 2} = 抛物线信号 $$

$$ \向右箭头 u(t) = {d^2x(t) \over dt^2} $$

$$ \右箭头 r(t) = {dx(t) \over dt} $$

### 符号函数

正负号函数表示为 sgn(t)。其定义为 sgn(t) = $ \left\{\begin{matrix}1 & t>0\\ 0 & t=0\\ -1 & t<0 \end{matrix}\right。$

![符号函数](img/7c60ac569d0215dcf87164b6012e67c8.png)

sgn(t) = 2u(t) – 1

### 指数信号

指数信号的形式为 x(t) = $e^{\alpha t}$。

指数的形状可以由$\alpha$定义。

**情况 i:**如果 $\alpha$ = 0 $\to$ x(t) = $e^0$ = 1

![指数信号](img/663ece869f4c5236cb54ac579ae899b1.png)

**情况 ii：**如果 $\alpha$ < 0 即 -ve 则 x(t) = $e^{-\alpha t}$。该形状称为指数衰减。

![指数信号](img/8c92be869509481ac045f081e3f4a1de.png)

**情况 iii:**如果 $\alpha$ > 0 即 +ve 则 x(t) = $e^{\alpha t}$。该形状称为指数上升。

![指数信号](img/affffe2f76d1ae8f63b747bd3f129af2.png)

### 矩形信号

记为 x(t) 并定义为

![矩形信号](img/7bf3db735f1c9197112373ba92d9f31d.png)

### 三角信号

记为 x(t)

![三角信号](img/f8c4dd2aaa7dd9cc5d1a518409287eca.png)

### 正弦信号

正弦信号的形式为 x(t) = A cos(${w}_{0}\,\pm \phi$) 或 A sin(${w}_{0}\,\pm \phi$ ）

![正弦信号](img/317ddd887e0fdffc397e0070f75fc608.png)

其中 T [0] = $ 2\pi \over {w}_{0} $

### 正弦函数

记为sinc(t)，定义为sinc

$$ (t) = {sin \pi t \over \pi t} $$

$$ = 0\, \text{对于 t} = \pm 1, \pm 2, \pm 3 ... $$

![正弦函数](img/12c1139fa57524af0e66ef3bdf108d83.png)

### 采样功能

它被表示为 sa(t) 并定义为

$$sa(t) = {sin t \over t}$$

$$= 0 \,\, \text{对于 t} = \pm \pi,\, \pm 2 \pi,\, \pm 3 \pi \,... $$

![采样功能](img/98add2d0aba3ca5ed3926acb6e00402a.png)