# Python Pandas - 面板

面板是数据的 3D 容器。术语`面板数据`源自计量经济学，部分原因是 pandas - `pan(el)-da(ta)` -s 这个名称。

3 个轴的名称旨在为描述涉及面板数据的操作提供一些语义含义。他们是 -

*   `items` - 轴 0，每个项目对应于其中包含的一个 DataFrame。
*   `Major_axis` - 轴 1，它是每个 DataFrame 的索引（行）。
*   `minor_axis` - 轴 2，它是每个 DataFrame 的列。

## `pandas.Panel()`

可以使用以下构造函数创建面板 -

```
pandas.Panel(data, items, major_axis, minor_axis, dtype, copy)
```

构造函数的参数如下 -

| 范围 | 描述 |
| --- | --- |
| `data` | 数据采用多种形式，例如 `ndarray`、`series`、`map`、`lists`、`dict`、`constants` 以及另一个 `DataFrame` |
| `items` | 轴=0 |
| `major_axis` | 轴=1 |
| `minor_axis` | 轴=2 |
| `dtype` | 每列的数据类型 |
| `copy` | 复制数据。默认，`False` |

## 创建面板

可以使用多种方式创建面板，例如 -

*   来自 `ndarrays`
*   来自 `DataFrames` 的字典

### 来自 3D `ndarray`

[*现场演示*](http://tpcg.io/joQRq9)
```
# creating an empty panel
import pandas as pd
import numpy as np

data = np.random.rand(2,4,5)
p = pd.Panel(data)
print p
```

其输出如下 -

```
<class 'pandas.core.panel.Panel'>
Dimensions: 2 (items) x 4 (major_axis) x 5 (minor_axis)
Items axis: 0 to 1
Major_axis axis: 0 to 3
Minor_axis axis: 0 to 4
```

**注意** - 观察空面板和上面面板的尺寸，所有对象都是不同的。

### 来自 `DataFrame` 对象的字典

[*现场演示*](http://tpcg.io/2lC1h3)
```
#creating an empty panel
import pandas as pd
import numpy as np

data = {'Item1' : pd.DataFrame(np.random.randn(4, 3)), 
   'Item2' : pd.DataFrame(np.random.randn(4, 2))}
p = pd.Panel(data)
print p
```

其输出如下 -

```
Dimensions: 2 (items) x 4 (major_axis) x 3 (minor_axis)
Items axis: Item1 to Item2
Major_axis axis: 0 to 3
Minor_axis axis: 0 to 2
```

### 创建一个空面板

可以使用面板构造函数创建一个空面板，如下所示 -

[*现场演示*](http://tpcg.io/6IoJuL)
```
#creating an empty panel
import pandas as pd
p = pd.Panel()
print p
```

其输出如下 -

```
<class 'pandas.core.panel.Panel'>
Dimensions: 0 (items) x 0 (major_axis) x 0 (minor_axis)
Items axis: None
Major_axis axis: None
Minor_axis axis: None
```

## 从面板中选择数据

使用从面板中选择数据 -

*   `items`
*   `major_axis`
*   `minor_axis`

### 使用 `items`

[*现场演示*](http://tpcg.io/c7pygU)
```
# creating an empty panel
import pandas as pd
import numpy as np
data = {'Item1' : pd.DataFrame(np.random.randn(4, 3)), 
   'Item2' : pd.DataFrame(np.random.randn(4, 2))}
p = pd.Panel(data)
print p['Item1']
```

其输出如下 -

```
            0          1          2
0    0.488224  -0.128637   0.930817
1    0.417497   0.896681   0.576657
2   -2.775266   0.571668   0.290082
3   -0.400538  -0.144234   1.110535
```

我们有两个项目，并且检索了项目 1。结果是一个具有 4 行和 3 列的 `DataFrame`，它们是`Major_axis`和`Minor_axis`维度。

### 使用 `major_axis`

可以使用方法`panel.major_xs(index)`访问数据。

[*现场演示*](http://tpcg.io/E7C5s4)
```
# creating an empty panel
import pandas as pd
import numpy as np
data = {'Item1' : pd.DataFrame(np.random.randn(4, 3)), 
   'Item2' : pd.DataFrame(np.random.randn(4, 2))}
p = pd.Panel(data)
print p.major_xs(1)
```

其输出如下 -

```
      Item1       Item2
0   0.417497    0.748412
1   0.896681   -0.557322
2   0.576657       NaN
```

### 使用 `minor_axis`

可以使用方法`panel.minor_xs(index)`访问数据。

[*现场演示*](http://tpcg.io/wj53EO)
```
# creating an empty panel
import pandas as pd
import numpy as np
data = {'Item1' : pd.DataFrame(np.random.randn(4, 3)), 
   'Item2' : pd.DataFrame(np.random.randn(4, 2))}
p = pd.Panel(data)
print p.minor_xs(1)
```

其输出如下 -

```
       Item1       Item2
0   -0.128637   -1.047032
1    0.896681   -0.557322
2    0.571668    0.431953
3   -0.144234    1.302466
```

**注意** - 观察尺寸的变化。