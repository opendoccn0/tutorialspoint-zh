# Python Pandas - 环境设置

* * *

标准 Python 发行版不与 Pandas 模块捆绑在一起。一个轻量级的替代方案是使用流行的 Python 包安装程序**pip 安装 NumPy。**

```
pip install pandas

```

如果您安装 Anaconda Python 包，Pandas 将默认安装，并包含以下内容 -

## Windows

*   **Anaconda**（来自[https://www.continuum.io](https://www.continuum.io)）是 SciPy 堆栈的免费 Python 发行版。它还适用于 Linux 和 Mac。

*   **Canopy** ( [https://www.enthought.com/products/canopy/](https://www.enthought.com/products/canopy) ) 既可以免费提供，也可以作为商业发行版提供，具有适用于 Windows、Linux 和 Mac 的完整 SciPy 堆栈。

*   **Python** (x,y) 是一个免费的 Python 发行版，带有适用于 Windows 操作系统的 SciPy 堆栈和 Spyder IDE。（可从[http://python-xy.github.io/](http://python-xy.github.io/)下载）

## Linux

各个 Linux 发行版的包管理器用于在 SciPy 堆栈中安装一个或多个包。

**对于 Ubuntu 用户**

```
sudo apt-get install python-numpy python-scipy python-matplotlibipythonipythonnotebook
python-pandas python-sympy python-nose

```

**对于 Fedora 用户**

```
sudo yum install numpyscipy python-matplotlibipython python-pandas sympy
python-nose atlas-devel

```