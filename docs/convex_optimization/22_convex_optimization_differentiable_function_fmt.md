# 凸优化 - 可微函数

---

设 `S` 为 `$\mathbb{R}^n$` 中的非空开集，则 `$f:S\rightarrow \mathbb{R}$` 被称为在 `$\hat{x} \in S$` 处可微，如果存在一个称为梯度向量的向量 `$\bigtriangledown f\left ( \hat{x} \right )$` 和一个函数 `$\alpha :\mathbb{R}^n\rightarrow \mathbb{R}$` 使得

`$f\left ( x \right )=f\left ( \hat{x} \right )+\bigtriangledown f\left ( \hat{x} \right )^T\left ( x-\hat{x} \right )+\left\| x-\hat{x} \right\|\alpha \left ( \hat{x}, x-\hat{x} \right ), \forall x \in S$` 其中

`$\alpha \left (\hat{x}, x-\hat{x} \right )\rightarrow 0$`，`$\bigtriangledown f\left ( \hat{x} \right )=\left [ \frac{\partial f} {\partial x_1},\frac{\partial f}{\partial x_2},...,\frac{\partial f}{\partial x_n} \right ]_{x=\hat{x}}^{T}$`

## 定理

设 `S` 为 `$\mathbb{R}^n$` 中的非空开凸集，并令 `$f:S\rightarrow \mathbb{R}$` 在 `S` 上可微。那么，`f` 是凸函数当且仅当对于 `$ x_1,x_2 \in S$`，`$\bigtriangledown f\left ( x_2 \right )^T \left ( x_1-x_2 \right ) \leq f\left ( x_1 \right )-f\left ( x_2 \right )$`

### 证明

设 `f` 为凸函数。即，对于 `$x_1,x_2 \in S, \lambda \in \left ( 0, 1 \right )$`

`$f\left [ \lambda x_1+\left ( 1-\lambda \right )x_2 \right ]\leq \lambda f\left ( x_1 \right )+\left ( 1-\lambda \right )f\left ( x_2 \right )$`

`$ \Rightarrow f\left [ \lambda x_1+\left ( 1-\lambda \right )x_2 \right ]\leq \lambda \left ( f\left ( x_1 \right )-f\left ( x_2 \right ) \right )+f\left ( x_2 \right )$`

`$ \Rightarrow\lambda \left ( f\left ( x_1 \right )-f\left ( x_2 \right ) \right )\geq f\left ( x_2+\lambda \left ( x_1-x_2 \right ) \right )- f\left ( x_2 \right )$`

`$\Rightarrow \lambda \left ( f\left ( x_1 \right )-f\left ( x_2 \right ) \right )\geq f\left ( x_2 \right )+\bigtriangledown f\left ( x_2 \right )^ T\left ( x_1-x_2 \right )\lambda +$`

`$\left\| \lambda \left ( x_1-x_2 \right ) \right\|\alpha \left ( x_2,\lambda\left (x_1 - x_2 \right ) \right )-f\left ( x_2 \right )$`

其中 `$\alpha\left ( x_2, \lambda\left (x_1 - x_2 \right ) \right )\rightarrow 0$` as `$\lambda \rightarrow 0$`

两边除以 `$\lambda$`，我们得到 -

`$f\left ( x_1 \right )-f\left ( x_2 \right ) \geq \bigtriangledown f\left ( x_2 \right )^T \left ( x_1-x_2 \right )$`

### 交谈

设 `$x_1,x_2 \in S, \bigtriangledown f\left ( x_2 \right )^T \left ( x_1-x_2 \right ) \leq f\left ( x_1 \right )-f \left ( x_2 \right ) $`

证明 `f` 是凸的。

由于 `S` 是凸的，`$x_3=\lambda x_1+\left (1-\lambda \right )x_2 \in S, \lambda \in \left ( 0, 1 \right )$`

由于 `$x_1, x_3 \in S$`，因此

`$f\left ( x_1 \right )-f \left ( x_3 \right ) \geq \bigtriangledown f\left ( x_3 \right )^T \left ( x_1 -x_3\right )$`

`$ \Rightarrow f\left ( x_1 \right )-f \left ( x_3 \right )\geq \bigtriangledown f\left ( x_3 \right )^T \left ( x_1 - \lambda x_1-\left (1-\lambda \right)x_2\right)$`

`$ \Rightarrow f\left ( x_1 \right )-f \left ( x_3 \right )\geq \left ( 1- \lambda\right )\bigtriangledown f\left ( x_3 \right )^T \left ( x_1 - x_2 \right )$`

由于 `$x_2, x_3 \in S$` 因此

`$f\left ( x_2 \right )-f\left ( x_3 \right )\geq \bigtriangledown f\left ( x_3 \right )^T\left ( x_2-x_3 \right )$`

`$\Rightarrow f\left ( x_2 \right )-f\left ( x_3 \right )\geq \bigtriangledown f\left ( x_3 \right )^T\left ( x_2-\lambda x_1-\left ( 1-\lambda \right)x_2 \right )$`

`$\Rightarrow f\left ( x_2 \right )-f\left ( x_3 \right )\geq \left ( -\lambda \right )\bigtriangledown f\left ( x_3 \right )^T\left ( x_1-x_2 \right )$`

因此，结合上述方程，我们得到 -

`$\lambda \left ( f\left ( x_1 \right )-f\left ( x_3 \right ) \right )+\left ( 1- \lambda \right )\left ( f\left ( x_2 \right )-f \left ( x_3 \right ) \right )\geq 0$`

`$\Rightarrow f\left ( x_3\right )\leq \lambda f\left ( x_1 \right )+\left ( 1-\lambda \right )f\left ( x_2 \right )$`

## 定理

设 `S` 为 `$\mathbb{R}^n$` 中的非空开凸集，并设 `$f:S \rightarrow \mathbb{R}$` 在 `S` 上可微，则 `f` 在 `S` 上是凸的当且仅当任意 `$x_1,x_2 \in S,\left ( \bigtriangledown f \left ( x_2 \right )-\bigtriangledown f \left ( x_1 \right ) \right )^T \left ( x_2-x_1 \right ) \geq 0 $`

### 证明

设 `f` 是凸函数，然后使用前面的定理 -

`$\bigtriangledown f\left ( x_2 \right )^T\left ( x_1-x_2 \right )\leq f\left ( x_1 \right )-f\left ( x_2 \right )$` 和

`$\bigtriangledown f\left ( x_1 \right )^T\left ( x_2-x_1 \right )\leq f\left ( x_2 \right )-f\left ( x_1 \right )$`

将上面两个方程相加，我们得到 -

`$\bigtriangledown f\left ( x_2 \right )^T\left ( x_1-x_2 \right )+\bigtriangledown f\left ( x_1 \right )^T\left ( x_2-x_1 \right )\leq 0$`

`$\Rightarrow \left ( \bigtriangledown f\left ( x_2 \right )-\bigtriangledown f\left ( x_1 \right ) \right )^T\left ( x_1-x_2 \right )\leq 0$`

`$\Rightarrow \left ( \bigtriangledown f\left ( x_2 \right )-\bigtriangledown f\left ( x_1 \right ) \right )^T\left ( x_2-x_1 \right )\geq 0$`

### 交谈

令对于任何 `$x_1,x_2 \in S,\left (\bigtriangledown f \left ( x_2\right )- \bigtriangledown f \left ( x_1\right )\right )^T \left ( x_2-x_1\right )\geq 0$`

证明 `f` 是凸的。

设`$x_1,x_2 \in S$`，则根据均值定理，`$\frac{f\left ( x_1\right )-f\left ( x_2\right )}{x_1-x_2}=\bigtriangledown f\left ( x\right ),x \in \left ( x_1, x_2\right ) \Rightarrow x= \lambda x_1+\left ( 1-\lambda\right )x_2$` 因为 `S` 是凸集。

`$\Rightarrow f\left ( x_1 \right )- f\left ( x_2 \right )=\left ( \bigtriangledown f\left ( x \right )^T \right )\left ( x_1-x_2 \right )$`

对于 `$x,x_1$`，我们知道 -

`$\left ( \bigtriangledown f\left ( x \right )-\bigtriangledown f\left ( x_1 \right ) \right )^T\left ( x-x_1 \right )\geq 0$`

`$\Rightarrow \left ( \bigtriangledown f\left ( x \right )-\bigtriangledown f\left ( x_1 \right ) \right )^T\left ( \lambda x_1+\left ( 1-\lambda \right )x_2- x_1 \right )\geq 0$`

`$\Rightarrow \left ( \bigtriangledown f\left ( x \right )- \bigtriangledown f\left ( x_1 \right )\right )^T\left ( 1- \lambda \right )\left ( x_2-x_1 \right )\geq 0$`

`$\Rightarrow \bigtriangledown f\left ( x \right )^T\left ( x_2-x_1 \right )\geq \bigtriangledown f\left ( x_1 \right )^T\left ( x_2-x_1 \right )$`

结合上述方程，我们得到 -

`$\Rightarrow \bigtriangledown f\left ( x_1 \right )^T\left ( x_2-x_1 \right )\leq f\left ( x_2 \right )-f\left ( x_1 \right )$`

因此，使用最后一个定理，`f` 是凸函数。

## 二次可微函数

设 `S` 为 `$\mathbb{R}^n$` 的非空子集，并设 `$f:S\rightarrow \mathbb{R}$` 则 `f` 被称为在 `$\bar{x} \in S$` 处二次可微，如果存在向量 `$\bigtriangledown f\left (\bar{x}\right )$`、`$n \times n$` 矩阵 `$H\left (x\right )$`（称为 Hessian 矩阵）和函数 `$\alpha： \mathbb{R}^n \rightarrow \mathbb{R}$` 使得 `$f\left ( x \right )=f\left ( \bar{x}+x-\bar{x} \right )=f\left ( \bar{x} \right )+\bigtriangledown f\left ( \bar{x} \right )^T\left ( x-\bar{x} \right )+\frac{1}{2}\left ( x-\bar{x} \right )^T H\left ( \bar{x} \right )\left ( x-\bar{x} \right ) + \left\| x-\bar{x} \right\|^2 \alpha \left ( \bar{x}, x-\bar{x} \right )$`

其中 `$ \alpha \left ( \bar{x}, x-\bar{x} \right )\rightarrow 0$` as `$x\rightarrow \bar{x}$`