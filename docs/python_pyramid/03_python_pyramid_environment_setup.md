# Python Pyramid - 环境设置

* * *

建议在安装了Python 3.6或以上版本的系统上安装Pyramid包。Pyramid 可以安装在 Linux、MacOS 以及 Windows 平台上。最简单的安装方法是使用 PIP 安装程序，最好在 Python 虚拟环境下。

```
pip3 install pyramid

```

**虽然 Pyramid Web 应用程序可以使用作为wsgiref**模块一部分的内置 WSGI 开发服务器来运行，但不建议在生产环境中使用。因此，我们还安装了 Waitress，一个生产质量的纯 Python WSGI 服务器（也是 Pylons 项目的一部分）。

```
pip3 install waitress

```

这将安装 Pyramid（2.0 版）、Waitress（2.1.2 版）以及 Pylon 项目的其他依赖项（例如 WebOb、PasteDeploy 等）。要检查安装的内容，请运行 pip freeze 命令。

```
pip3 freeze
hupper==1.10.3
PasteDeploy==2.1.1
plaster==1.0
plaster-pastedeploy==0.7
pyramid==2.0
translationstring==1.4
venusian==3.0.0
waitress==2.1.2
WebOb==1.8.7
zope.deprecation==4.4.0
zope.interface==5.4.0

```