# 聚类算法 - 层次聚类

## 层次聚类简介

层次聚类是另一种无监督学习算法，用于将具有相似特征的未标记数据点分组在一起。层次聚类算法分为以下两类 -

`凝聚层次算法` - 在凝聚层次算法中，每个数据点被视为单个集群，然后连续合并或凝聚（自下而上的方法）集群对。簇的层次结构表示为树状图或树结构。

`分裂分层算法` - 另一方面，在分裂分层算法中，所有数据点都被视为一个大簇，聚类过程涉及将一个大簇划分（自上而下的方法）为多个小簇。

## 执行凝聚层次聚类的步骤

我们将解释最常用和最重要的层次聚类，即凝聚。执行相同操作的步骤如下 -

*   **步骤 1** - 将每个数据点视为单个簇。因此，我们一开始就会有 K 个簇。开始时数据点的数量也将为 K。
*   **步骤 2** - 现在，在这一步中，我们需要通过连接两个最近的数据点来形成一个大集群。这将产生总共 K-1 个簇。
*   **步骤 3** - 现在，为了形成更多集群，我们需要加入两个壁橱集群。这将产生总共 K-2 个簇。
*   **步骤 4** - 现在，要形成一个大簇，请重复上述三个步骤，直到 K 变为 0，即没有更多数据点可供加入。
*   **步骤 5** - 最后，在创建一个大簇后，树状图将用于根据问题划分为多个簇。

## 树状图在凝聚层次聚类中的作用

正如我们在上一步中讨论的，一旦大簇形成，树状图的作用就开始了。根据我们的问题，树状图将用于将集群拆分为相关数据点的多个集群。可以借助以下示例来理解 -

### 示例1

为了理解，让我们从导入所需的库开始，如下所示 -

```
%matplotlib inline
import matplotlib.pyplot as plt
import numpy as np
```

接下来，我们将绘制为本示例获取的数据点 -

```
X = np.array([[7,8],[12,20],[17,19],[26,15],[32,37],[87,75],[73,85], [62,80],[73,60],[87,96],])
labels = range(1, 11)
plt.figure(figsize=(10, 7))
plt.subplots_adjust(bottom=0.1)
plt.scatter(X[:,0],X[:,1], label='True Position')
for label, x, y in zip(labels, X[:, 0], X[:, 1]):
   plt.annotate(label,xy=(x, y), xytext=(-3, 3),textcoords='offset points', ha='right', va='bottom')
plt.show()
```

![随机点](img/6f6bba92ce069be157d54166229424de.png)

从上图中，很容易看出我们在输出数据点中有两个集群，但在现实世界的数据中，可能有数千个集群。接下来，我们将使用 Scipy 库绘制数据点的树状图 -

```
from scipy.cluster.hierarchy import dendrogram, linkage
from matplotlib import pyplot as plt
linked = linkage(X, 'single')
labelList = range(1, 11)
plt.figure(figsize=(10, 7))
dendrogram(linked, orientation='top',labels=labelList, distance_sort='descending',show_leaf_counts=True)
plt.show()
```

![建筑](img/a3356ce240ec577906b978a783309949.png)

现在，一旦形成大簇，就选择最长的垂直距离。然后通过它绘制一条垂直线，如下图所示。当水平线在两点与蓝线相交时，簇的数量将为两个。

![红楼](img/f2e09385c1ef6da006fe1bd99f147104.png)

接下来，我们需要导入用于聚类的类，并调用其 `fit_predict` 方法来预测聚类。我们正在导入 `sklearn.cluster` 库的 `AgglomerativeClustering` 类 -

```
from sklearn.cluster import AgglomerativeClustering
cluster = AgglomerativeClustering(n_clusters=2, affinity='euclidean', linkage='ward')
cluster.fit_predict(X)
```

接下来，借助以下代码绘制集群 -

```
plt.scatter(X[:,0],X[:,1], c=cluster.labels_, cmap='rainbow')
```

![随机红点](img/b7e90f184a56b84ff702a883d62b576a.png)

上图显示了我们数据点的两个集群。

### 示例2

正如我们从上面讨论的简单示例中理解树形图的概念一样，让我们转向另一个示例，在该示例中，我们使用分层聚类在皮马印第安糖尿病数据集中创建数据点的聚类 -

```
import matplotlib.pyplot as plt
import pandas as pd
%matplotlib inline
import numpy as np
from pandas import read_csv
path = r"C:\pima-indians-diabetes.csv"
headernames = ['preg', 'plas', 'pres', 'skin', 'test', 'mass', 'pedi', 'age', 'class']
data = read_csv(path, names=headernames)
array = data.values
X = array[:,0:8]
Y = array[:,8]
data.shape
(768, 9)
data.head()
```

| slno。 | 预浸料 | 普拉斯 | 普雷斯 | 皮肤 | 测试 | 大量的 | 足部 | 年龄 | 班级 |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 6 | 148 | 72 | 35 | 0 | 33.6 | 0.627 | 50 | 1 |
| 1 | 1 | 85 | 66 | 29 | 0 | 26.6 | 0.351 | 31 | 0 |
| 2 | 8 | 183 | 64 | 0 | 0 | 23.3 | 0.672 | 32 | 1 |
| 3 | 1 | 89 | 66 | 23 | 94 | 28.1 | 0.167 | 21 | 0 |
| 4 | 0 | 137 | 40 | 35 | 168 | 43.1 | 2.288 | 33 | 1 |

```
patient_data = data.iloc[:, 3:5].values
import scipy.cluster.hierarchy as shc
plt.figure(figsize=(10, 7))
plt.title("Patient Dendograms")
dend = shc.dendrogram(shc.linkage(data, method='ward'))
```

![绿色建筑](img/01e36d744f430f24fafc8629ffd41a43.png)

```
from sklearn.cluster import AgglomerativeClustering
cluster = AgglomerativeClustering(n_clusters=4, affinity='euclidean', linkage='ward')
cluster.fit_predict(patient_data)
plt.figure(figsize=(10, 7))
plt.scatter(patient_data[:,0], patient_data[:,1], c=cluster.labels_, cmap='rainbow')
```

![棕色的](img/a8b8927e5b586bc8a0d450f203296480.png)