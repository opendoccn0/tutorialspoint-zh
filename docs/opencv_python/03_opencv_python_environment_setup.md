# OpenCV Python - 环境设置

* * *

在大多数情况下，使用 pip 应该足以在您的计算机上安装 OpenCV-Python。

用于安装 pip 的命令如下 -

```
pip install opencv-python

```

建议在新的虚拟环境中执行此安装。OpenCV-Python的当前版本是4.5.1.48，可以通过以下命令进行验证 -

```
>>> import cv2
>>> cv2.__version__
'4.5.1'

```

由于 OpenCV-Python 依赖于 NumPy，因此它也会自动安装。或者，您可以安装 Matplotlib 来渲染某些图形输出。

在 Fedora 上，您可以通过下面提到的命令安装 OpenCV-Python -

```
$ yum install numpy opencv*

```

OpenCV-Python 也可以通过从 [http://sourceforge.net](https://sourceforge.net/projects/opencvlibrary/)上提供的源代码进行构建来安装，请遵循同样的安装说明。