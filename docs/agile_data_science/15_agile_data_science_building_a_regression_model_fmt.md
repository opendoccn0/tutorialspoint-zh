# 建立回归模型

逻辑回归是指用于预测类别因变量概率的机器学习算法。在逻辑回归中，因变量是二元变量，由编码为 1（布尔值 true 和 false）的数据组成。

在本章中，我们将重点关注使用连续变量在 Python 中开发回归模型。线性回归模型的示例将重点关注 CSV 文件中的数据探索。

分类目标是预测客户是否会认购（1/0）定期存款。

```python
import pandas as pd
import numpy as np
from sklearn import preprocessing
import matplotlib.pyplot as plt

plt.rc("font", size=14)
from sklearn.linear_model import LogisticRegression
from sklearn.cross_validation import train_test_split

import seaborn as sns
sns.set(style="white")
sns.set(style="whitegrid", color_codes=True)
data = pd.read_csv('bank.csv', header=0)
data = data.dropna()
print(data.shape)
print(list(data.columns))
```

## 使用Jupyter Notebook实现

按照以下步骤使用“Jupyter Notebook”在 Anaconda Navigator 中实现上述代码 -

**步骤 1** - 使用 Anaconda Navigator 启动 Jupyter Notebook。

![首先是 Jupyter 笔记本](img/5f5bf0e59ee518356055cb3c39b5fb56.png)

![Jupyter 笔记本第二](img/abfe5c6e8a521731342508567c74f849.png)

**步骤 2** - 上传 csv 文件以系统方式获取回归模型的输出。

![Jupyter 笔记本第三](img/8c53044108171d95bc9b7a08a03ea079.png)

**步骤 3** - 创建一个新文件并执行上述代码行以获得所需的输出。

![Jupyter 笔记本第四](img/8596a3c46ec0e228616c51bde834bc63.png)

![Jupyter 笔记本第五](img/31089ea24e7b7fb28fee7ac9a6107c4d.png)