# 部署预测系统

---

在此示例中，我们将学习如何创建和部署预测模型，该模型有助于使用`python`脚本预测房价。用于部署预测系统的重要框架包括`Anaconda`和`Jupyter Notebook`。

请按照以下步骤部署预测系统 -

`步骤 1` - 实现以下代码将`csv`文件中的值转换为关联值。

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import mpl_toolkits

%matplotlib inline
data = pd.read_csv("kc_house_data.csv")
data.head()
```

上面的代码生成以下输出 -

![以上代码生成](img/f1e597a48d8ed425e68fcc279d52c807.png)

`步骤 2` - 执行描述函数以获取`csv`文件属性中包含的数据类型。

```python
data.describe()
```

![描述功能](img/3653217bdca32cfb2fa45efe0f4234d8.png)

`步骤 3` - 我们可以根据我们创建的预测模型的部署删除关联值。

```python
train1 = data.drop(['id', 'price'],axis=1)
train1.head()
```

![相关值](img/12e6645bae4a6b89b33428909c14b613.png)

`步骤 4` - 您可以根据记录可视化数据。数据可用于数据科学分析和白皮书输出。

```python
data.floors.value_counts().plot(kind='bar')
```

![数据科学分析](img/d96120b6471a0a3228e6b240b9e53e35.png)