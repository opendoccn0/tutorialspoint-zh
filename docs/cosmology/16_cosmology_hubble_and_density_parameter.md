# 宇宙学 - 哈勃和密度参数

* * *

在本章中，我们将讨论密度和哈勃参数。

## 哈勃参数

哈勃参数定义如下 -

$$H(t) \equiv \frac{da/dt}{a}$$

它测量比例因子变化的速度。更一般地，比例因子的演变由弗里德曼方程确定。

$$H^2(t) \equiv \left ( \frac{\dot{a}}{a} \right )^2 = \frac{8\pi G}{3}\rho - \frac{kc^ 2}{a^2} + \frac{\wedge}{3}$$

其中，**∧**是宇宙学常数。

对于平坦的宇宙，k = 0，因此弗里德曼方程变为 -

$$\left ( \frac{\dot{a}}{a} \right )^2 = \frac{8\pi G}{3}\rho + \frac{\wedge}{3}$$

对于物质主导的宇宙，密度变化为 -

$$\frac{\rho_m}{\rho_{m,0}} = \left ( \frac{a_0}{a} \right )^3 \Rightarrow \rho_m = \rho_{m,0}a^{- 3}$$

并且，对于辐射主导的宇宙，密度变化为 -

$$\frac{\rho_{rad}}{\rho_{rad,0}} = \left ( \frac{a_0}{a} \right )^4 \Rightarrow \rho_{rad} = \rho_{rad, 0}a^{-4}$$

目前，我们生活在一个物质主导的宇宙中。因此，考虑 $\rho ≡ \rho_m$，我们得到 -

$$\left ( \frac{\dot{a}}{a} \right )^2 = \frac{8\pi G}{3}\rho_{m,0}a^{-3} + \frac {\楔子}{3}$$

宇宙常数和暗能量密度的关系如下 -

$$\rho_\wedge = \frac{\wedge}{8 \pi G} \Rightarrow \wedge = 8\pi G\rho_\wedge$$

由此，我们得到 -

$$\left ( \frac{\dot{a}}{a} \right )^2 = \frac{8\pi G}{3}\rho_{m,0}a^{-3} + \frac {8 \pi G}{3} \rho_\楔$$

此外，临界密度和哈勃常数的关系如下 -

$$\rho_{c,0} = \frac{3H_0^2}{8 \pi G} \Rightarrow \frac{8\pi G}{3} = \frac{H_0^2}{\rho_{c, 0}}$$

由此，我们得到 -

$$\left ( \frac{\dot{a}}{a} \right )^2 = \frac{H_0^2}{\rho_{c,0}}\rho_{m,0}a^{- 3} + \frac{H_0^2}{\rho_{c,0}}\rho_\楔$$

$$\left ( \frac{\dot{a}}{a} \right )^2 = H_0^2\Omega_{m,0}a^{-3} + H_0^2\Omega_{\wedge,0 }$$

$$(\dot{a})^2 = H_0^2\Omega_{m,0}a^{-1} + H_0^2\Omega_{\wedge,0}a^2$$

$$\left ( \frac{\dot{a}}{H_0} \right )^2 = \Omega_{m,0}\frac{1}{a} + \Omega_{\wedge,0}a^2 $$

$$\left ( \frac{\dot{a}}{H_0} \right )^2 = \Omega_{m,0}(1+z) + \Omega_{\wedge,0}\frac{1}{ (1+z)^2}$$

$$\left ( \frac{\dot{a}}{H_0} \right)^2 (1+z)^2 = \Omega_{m,0}(1+z)^3 + \Omega_{\wedge ,0}$$

$$\left ( \frac{\dot{a}}{H_0} \right)^2 \frac{1}{a^2} = \Omega_{m,0}(1 + z)^3 + \Omega_ {\楔子,0}$$

$$\left ( \frac{H(z)}{H_0} \right )^2 = \Omega_{m,0}(1+z)^3 + \Omega_{\wedge,0}$$

这里，$H(z)$ 是与红移相关的哈勃参数。可以修改它以包括辐射密度参数 $\Omega_{rad}$ 和曲率密度参数 $\Omega_k$。修改后的方程是 -

$$\left ( \frac{H(z)}{H_0} \right )^2 = \Omega_{m,0}(1+z)^3 + \Omega_{rad,0}(1+z)^ 4+\Omega_{k,0}(1+z)^2+\Omega_{\楔形,0}$$

$$或者，\: \left ( \frac{H(z)}{H_0} \right)^2 = E(z)$$

$$或者，\: H(z) = H_0E(z)^{\frac{1}{2}}$$

在哪里，

$$E(z) \equiv \Omega_{m,0}(1 + z)^3 + \Omega_{rad,0}(1+z)^4 + \Omega_{k,0}(1+z) ^2+\Omega_{\楔形,0}$$

这表明哈勃参数随时间变化。

对于**爱因斯坦-德西特**宇宙，$\Omega_m = 1，\Omega_\wedge = 0，k = 0$。

将这些值放入，我们得到 -

$$H(z) = H_0(1+z)^{\frac{3}{2}}$$

它显示了爱因斯坦-德西特宇宙的哈勃参数的时间演化。

## 密度参数

密度参数 $\Omega$ 定义为实际（或观察到的）密度 ρ 与临界密度 $\rho_c$ 的比率。对于任何数量 $x$ ，相应的密度参数 $\Omega_x$ 可以在数学上表示为 -

$$\Omega_x = \frac{\rho_x}{\rho_c}$$

对于所考虑的不同数量，我们可以定义以下密度参数。

| 编号 | 数量 | 密度参数 |
| 1 | 重子 | $\Omega_b = \frac{\rho_b}{\rho_c}$ |
| 2 | 物质（重子+暗） | $\Omega_m = \frac{\rho_m}{\rho_c}$ |
| 3 | 暗能量 | $\Omega_\wedge = \frac{\rho_\wedge}{\rho_c}$ |
| 4 | 辐射 | $\Omega_{rad} = \frac{\rho_{rad}}{\rho_c}$ |

其中的符号具有其通常的含义。

### 需要记住的要点

*   **比例因子的演变由弗里德曼方程**决定。

*   **H(z)**是与红移相关的哈勃参数。

*   **哈勃参数**随时间变化。

*   密度**参数**定义为实际（或观察到）密度与临界密度的比率。