# 凸优化 - Jensen 不等式

设 $S$ 为 $\mathbb{R}^n$ 中的非空凸集，$f:S \rightarrow \mathbb{R}$ 是一个函数。那么 $f$ 是凸的当且仅当对于每个整数 $k>0$，以及任意 $x_1,x_2,...,x_k \in S$，$\displaystyle\sum\limits_{i=1}^k \lambda_i=1$，$\lambda_i\geq 0, \forall i=1,2,...,k$，我们有：
$$f\left ( \displaystyle\sum\limits_{i=1}^k \lambda_ix_i \right )\leq \displaystyle\sum\limits_{i=1}^k \lambda _if\left ( x_i \right )$$

## 证明

通过对 $k$ 的归纳。

$k=1$：$x_1 \in S$，因此 $f\left ( \lambda_1 x_1\right ) \leq \lambda_1f\left (x_1\right )$ 因为 $\lambda_1=1$。

$k=2$：$\lambda_1+\lambda_2=1$ 和 $x_1, x_2 \in S$。
因此，$\lambda_1x_1+\lambda_2x_2 \in S$。
因此根据定义， $f\left ( \lambda_1 x_1 +\lambda_2 x_2 \right )\leq \lambda _1f\left ( x_1 \right )+\lambda _2f\left ( x_2 \right )$。

令该语句对于 $n < k$ 成立。

所以，
$$f\left ( \lambda_1 x_1+ \lambda_2 x_2+....+\lambda_k x_k\right )\leq \lambda_1 f\left (x_1 \right )+\lambda_2 f\left (x_2 \right )+...+ \lambda_k f\left (x_k \right )$$

$k=n+1$：设 $x_1, x_2,....,x_n,x_{n+1} \in S$ 和 $\displaystyle\sum\limits_{i=1}^{n+1} \mu_i= 1$。
因此 $\mu_1x_1+\mu_2x_2+.......+\mu_nx_n+\mu_{n+1} x_{n+1} \in S$。

因此，
$$f\left (\mu_1x_1+\mu_2x_2+...+\mu_nx_n+\mu_{n+1} x_{n+1} \right )$$
$$=f\left ( \left ( \mu_1+\mu_2+...+\mu_n \right)\frac{\mu_1x_1+\mu_2x_2+...+\mu_nx_n}{\mu_1+\mu_2+...+\mu_n}+\mu_{n+ 1}x_{n+1} \right)$$
$$=f\left ( \mu y+\mu_{n+1}x_{n+1} \right )$$
其中 $\mu=\mu_1+\mu_2+...+\mu_n$ 和 $y=\frac{\mu_1x_1+\mu_2x_2+...+\mu_nx_n}{\mu_1+\mu_2+...+\mu_n}$，以及 $\mu+\mu_{n+1}=1$，$y \in S$。

$\Rightarrow f\left ( \mu_1x_1+\mu_2x_2+...+\mu_nx_n+\mu_{n+1}x_{n+1}\right ) \leq \mu f\left ( y \right )+\mu_{n +1} f\left ( x_{n+1} \right )$

$\Rightarrow f\left ( \mu_1x_1+\mu_2x_2+...+\mu_nx_n+\mu_{n+1}x_{n+1}\right ) \leq$
$$\left ( \mu_1+\mu_2+...+\mu_n \right )f\left ( \frac{\mu_1x_1+\mu_2x_2+...+\mu_nx_n}{\mu_1+\mu_2+...+\mu_n} \right ) +\mu_{n+1}f\left ( x_{n+1} \right )$$

$\Rightarrow f\left ( \mu_1x_1+\mu_2x_2+...+\mu_nx_n +\mu_{n+1}x_{n+1}\right )\leq \left ( \mu_1+ \mu_2+ ...+\mu_n \right )$
$$\left [ \frac{\mu_1}{\mu_1+ \mu_2+ ...+\mu_n}f\left ( x_1 \right )+...+\frac{\mu_n}{\mu_1+ \mu_2+ ...+ \mu_n}f\left ( x_n \right ) \right ]+\mu_{n+1}f\left ( x_{n+1} \right )$$

$\Rightarrow f\left ( \mu_1x_1+\mu_2x_2+...+\mu_nx_n+\mu_{n+1}x_{n+1}\right )\leq \mu_1f\left ( x_1 \right )+\mu_2f\left ( x_2 \right )+....+\mu_{n+1}f\left ( x_{n+1} \right )$

故得证。