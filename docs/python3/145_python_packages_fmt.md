# Python - 包

在Python中，模块是扩展名为`.py`的Python脚本，包含类、函数等对象。Python中的包进一步扩展了模块化方法的概念。`Package`是一个包含一个或多个模块文件的文件夹；另外一个特殊文件`__init__.py`文件可能为空但可能包含包列表。

让我们创建一个名为`mypackage`的Python包。请按照以下步骤操作：

- 创建一个外部文件夹来保存`mypackage`的内容。让它的名字是`packagedemo`。
- 在其中创建另一个文件夹`mypackage`。这将是我们要构建的Python包。将在`mypackage`中创建两个Python模块`areafunctions.py`和`mathfunctions.py`。
- 在`mypackage`文件夹中创建一个空的`__init__.py`文件。
- 在外部文件夹中，我们稍后将存储一个Python脚本`example.py`来测试我们的包。

文件夹结构应如下所示：

![文件夹结构](img/8c86869657cdbf377e0a9f049a529503.png)

使用您最喜欢的代码编辑器，将以下两个Python模块保存在`mypackage`文件夹中。

```python
# mathfunctions.py
def sum(x,y):
   val = x+y
   return val

def average(x,y):
   val = (x+y)/2
   return val

def power(x,y):
   val = x**y
   return val
```

创建另一个Python脚本：

```python
# areafunctions.py
def rectangle(w,h):
   area = w*h
   return area

def circle(r):
   import math
   area = math.pi*math.pow(r,2)
   return area
```

现在让我们借助此包文件夹上方的Python脚本来测试`mypackage`包。请参阅上面的文件夹结构。

```python
#example.py
from mypackage.areafunctions import rectangle
print ("Area :", rectangle(10,20))

from mypackage.mathsfunctions import average
print ("average:", average(10,20))
```

该程序从`mypackage`导入函数。如果执行上述脚本，您应该得到以下输出：

```
Area : 200
average: 15.0
```

## 定义包列表

您可以将包中选定的函数或任何其他资源放入`__init__.py`文件中。让我们将以下代码放入其中。

```python
from .areafunctions import circle
from .mathsfunctions import sum, power
```

要从此包中导入可用函数，请将以下脚本另存为`testpackage.py`，位于包文件夹上方，如前所述。

```python
#testpackage.py
from mypackage import power, circle

print ("Area of circle:", circle(5))
print ("10 raised to 2:", power(10,2))
```

它将产生以下输出：

```
Area of circle: 78.53981633974483
10 raised to 2: 100
```

## 包安装

现在，我们可以从包文件夹上方的脚本访问包资源。为了能够在文件系统中的任何位置使用该包，您需要使用`PIP`实用程序安装它。

首先，将以下脚本保存在包文件夹级别的父文件夹中。

```python
#setup.py
from setuptools import setup
setup(name='mypackage',
version='0.1',
description='Package setup script',
url='#',
author='anonymous',
author_email='test@gmail.com',
license='MIT',
packages=['mypackage'],
zip_safe=False)
```

从命令提示符运行`PIP`实用程序，同时保留在父文件夹中。

```
C:\Users\user\packagedemo>pip3 install .
Processing c:\users\user\packagedemo
 Preparing metadata (setup.py) ... done
Installing collected packages: mypackage
 Running setup.py install for mypackage ... done
Successfully installed mypackage-0.1
```

您现在应该能够在任何环境中导入包的内容。

```
C:\Users>python
Python 3.11.2 (tags/v3.11.2:878ead1, Feb 7 2023, 16:38:35) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
>>> import mypackage
>>> mypackage.circle(5)
78.53981633974483
```