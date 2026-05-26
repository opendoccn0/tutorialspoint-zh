# SciPy - 输入和输出

* * *

`Scipy.io`（输入和输出）包提供了广泛的函数来处理不同格式的文件。其中一些格式是 -

*   MATLAB
*   室内设计语言
*   矩阵市场
*   海浪
*   阿尔夫
*   NETCDF 等

让我们详细讨论最常用的文件格式 -

## MATLAB

以下是用于加载和保存 .mat 文件的函数。

| 先生。没有。 | 功能说明 |
| --- | --- |
| 1 | `装载垫`加载 MATLAB 文件 |
| 2 | `保存马特`保存 MATLAB 文件 |
| 3 | `何斯马特`列出 MATLAB 文件内的变量 |

让我们考虑下面的例子。

```
import scipy.io as sio
import numpy as np

#Save a mat file
vect = np.arange(10)
sio.savemat('array.mat', {'vect':vect})

#Now Load the File
mat_file_content = sio.loadmat('array.mat')
Print mat_file_content
```

上述程序将生成以下输出。

```
{
   'vect': array([[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]]), '__version__': '1.0', 
   '__header__': 'MATLAB 5.0 MAT-file Platform: posix, Created on: Sat Sep 30 
   09:49:32 2017', '__globals__': []
}
```

我们可以看到数组以及元信息。如果我们想要检查 MATLAB 文件的内容而不将数据读入内存，请使用`whosmat`命令，如下所示。

```
import scipy.io as sio
mat_file_content = sio.whosmat('array.mat')
print mat_file_content
```

上述程序将生成以下输出。

```
[('vect', (1, 10), 'int64')]
```