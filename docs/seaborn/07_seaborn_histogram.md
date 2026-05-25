# Seaborn - 直方图

* * *

直方图通过沿着数据范围形成箱，然后绘制条形来显示每个箱中的观测值数量来表示数据分布。

Seaborn 附带了一些数据集，我们在前面的章节中使用了很少的数据集。我们已经学习了如何加载数据集以及如何查找可用数据集的列表。

Seaborn 附带了一些数据集，我们在前面的章节中使用了很少的数据集。我们已经学习了如何加载数据集以及如何查找可用数据集的列表。

## 例子

```
import pandas as pd
import seaborn as sb
from matplotlib import pyplot as plt
df = sb.load_dataset('iris')
sb.distplot(df['petal_length'],kde = False)
plt.show()

```

### 输出

![直方图](img/a296d83be8accd8604f831fcd050921c.png)

这里，**kde**标志设置为 False。因此，核估计图的表示将被删除，仅绘制直方图。