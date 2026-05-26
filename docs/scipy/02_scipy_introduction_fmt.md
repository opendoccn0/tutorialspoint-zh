# SciPy - 简介

* * *

SciPy，发音为 Sigh Pi，是一个科学 Python 开源软件，在 BSD 许可库下分发，用于执行数学、科学和工程计算。

SciPy 库依赖于 NumPy，它提供方便快捷的 N 维数组操作。SciPy 库专为与 NumPy 数组配合使用而构建，并提供许多用户友好且高效的数值实践，例如数值积分和优化例程。它们一起运行在所有流行的操作系统上，安装快速并且免费。NumPy 和 SciPy 易于使用，但功能强大，足以受到一些世界领先的科学家和工程师的依赖。

## SciPy 子包

SciPy 被组织成涵盖不同科学计算领域的子包。下表总结了这些 -

| 模块名 | 描述 |
| :--- | :--- |
| [`scipy.cluster`](https://docs.scipy.org/doc/scipy/reference/cluster.html#module-scipy.cluster) | 矢量量化/Kmeans |
| [`scipy.constants`](https://docs.scipy.org/doc/scipy/reference/constants.html#module-scipy.constants) | 物理和数学常数 |
| [`scipy.fftpack`](https://docs.scipy.org/doc/scipy/reference/fftpack.html#module-scipy.fftpack) | 傅里叶变换 |
| [`scipy.integrate`](https://docs.scipy.org/doc/scipy/reference/integrate.html#module-scipy.integrate) | 集成例程 |
| [`scipy.interpolate`](https://docs.scipy.org/doc/scipy/reference/interpolate.html#module-scipy.interpolate) | 插值法 |
| [`scipy.io`](https://docs.scipy.org/doc/scipy/reference/io.html#module-scipy.io) | 数据输入输出 |
| [`scipy.linalg`](https://docs.scipy.org/doc/scipy/reference/linalg.html#module-scipy.linalg) | 线性代数例程 |
| [`scipy.ndimage`](https://docs.scipy.org/doc/scipy/reference/ndimage.html#module-scipy.ndimage) | n维图像包 |
| [`scipy.odr`](https://docs.scipy.org/doc/scipy/reference/odr.html#module-scipy.odr) | 正交距离回归 |
| [`scipy.optimize`](https://docs.scipy.org/doc/scipy/reference/optimize.html#module-scipy.optimize) | 优化 |
| [`scipy.signal`](https://docs.scipy.org/doc/scipy/reference/signal.html#module-scipy.signal) | 信号处理 |
| [`scipy.sparse`](https://docs.scipy.org/doc/scipy/reference/sparse.html#module-scipy.sparse) | 稀疏矩阵 |
| [`scipy.spatial`](https://docs.scipy.org/doc/scipy/reference/spatial.html#module-scipy.spatial) | 空间数据结构和算法 |
| [`scipy.special`](https://docs.scipy.org/doc/scipy/reference/special.html#module-scipy.special) | 任何特殊的数学函数 |
| [`scipy.stats`](https://docs.scipy.org/doc/scipy/reference/stats.html#module-scipy.stats) | 统计数据 |

## 数据结构

SciPy 使用的基本数据结构是 NumPy 模块提供的多维数组。NumPy 提供了一些线性代数、傅里叶变换和随机数生成函数，但不具备 SciPy 中等效函数的通用性。