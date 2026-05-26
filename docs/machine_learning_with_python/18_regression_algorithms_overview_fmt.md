# 回归算法 - 概述

## 回归简介

回归是另一个重要且广泛使用的统计和机器学习工具。基于回归的任务的主要目标是预测给定输入数据的连续数值的输出标签或响应。输出将基于模型在训练阶段学到的内容。基本上，回归模型使用输入数据特征（自变量）及其相应的连续数值输出值（因变量或结果变量）来学习输入和相应输出之间的特定关联。

![变量](img/17c5cf96a9cf30a0becf77e49ff61117.png)

## 回归模型的类型

![回归](img/9a11ea1c88c119f21cf712a6c01b5d7b.png)

回归模型有以下两种类型 -

简单回归模型 - 这是最基本的回归模型，其中预测是根据数据的单个单变量特征形成的。

多元回归模型 - 顾名思义，在此回归模型中，预测是根据数据的多个特征形成的。

## 用 Python 构建回归器

Python 中的回归器模型可以像我们构建分类器一样构建。Scikit-learn 是一个用于机器学习的 Python 库，也可用于在 Python 中构建回归器。

在下面的示例中，我们将构建基本回归模型，将一条线拟合到数据，即线性回归器。在 Python 中构建回归器的必要步骤如下 -

### 第1步：导入必要的python包

为了使用 scikit-learn 构建回归器，我们需要将其与其他必要的包一起导入。我们可以使用以下脚本导入 -

```python
import numpy as np
from sklearn import linear_model
import sklearn.metrics as sm
import matplotlib.pyplot as plt
```

### 第2步：导入数据集

导入必要的包后，我们需要一个数据集来构建回归预测模型。我们可以从 sklearn 数据集导入它，也可以根据我们的要求使用其他数据集。我们将使用保存的输入数据。我们可以借助以下脚本导入它 -

```python
input = r'C:\linear.txt'
```

接下来，我们需要加载这些数据。我们使用 `np.loadtxt` 函数来加载它。

```python
input_data = np.loadtxt(input, delimiter=',')
X, y = input_data[:, :-1], input_data[:, -1]
```

### 第 3 步：将数据组织到训练和测试集中

由于我们需要在看不见的数据上测试我们的模型，因此我们将数据集分为两部分：训练集和测试集。以下命令将执行它 -

```python
training_samples = int(0.6 * len(X))
testing_samples = len(X) - num_training

X_train, y_train = X[:training_samples], y[:training_samples]

X_test, y_test = X[training_samples:], y[training_samples:]
```

### 步骤4：模型评估与预测

将数据划分为训练和测试后，我们需要构建模型。为此，我们将使用 Scikit-learn 的 `LinearRegression()` 函数。以下命令将创建一个线性回归器对象。

```python
reg_linear= linear_model.LinearRegression()
```

接下来，使用训练样本训练该模型，如下所示 -

```python
reg_linear.fit(X_train, y_train)
```

现在，最后我们需要用测试数据进行预测。

```python
y_test_pred = reg_linear.predict(X_test)
```

### 第 5 步：绘图和可视化

预测后，我们可以借助以下脚本绘制和可视化它 -

**例子**

```python
plt.scatter(X_test, y_test, color='red')
plt.plot(X_test, y_test_pred, color='black', linewidth=2)
plt.xticks(())
plt.yticks(())
plt.show()
```

**输出**

![线](img/3b676259ab20d7e41901b75d0b35e0cc.png)

在上面的输出中，我们可以看到数据点之间的回归线。

### 第6步：性能计算

我们还可以借助各种性能指标来计算回归模型的性能，如下所示 -

**例子**

```python
print("Regressor model performance:")
print("Mean absolute error(MAE) =", round(sm.mean_absolute_error(y_test, y_test_pred), 2))
print("Mean squared error(MSE) =", round(sm.mean_squared_error(y_test, y_test_pred), 2))
print("Median absolute error =", round(sm.median_absolute_error(y_test, y_test_pred), 2))
print("Explain variance score =", round(sm.explained_variance_score(y_test, y_test_pred), 2))
print("R2 score =", round(sm.r2_score(y_test, y_test_pred), 2))
```

**输出**

```
Regressor model performance:
Mean absolute error(MAE) = 1.78
Mean squared error(MSE) = 3.89
Median absolute error = 2.01
Explain variance score = -0.09
R2 score = -0.09
```

## 机器学习回归算法的类型

最有用和最流行的 ML 回归算法是线性回归算法，它进一步分为两种类型，即 -

*   简单线性回归算法
*   多元线性回归算法。

我们将在下一章讨论它并用 Python 实现它。

## 应用领域

ML回归算法的应用如下：

预测或预测分析 - 回归的重要用途之一是预测或预测分析。例如，我们可以预测GDP、石油价格或者简单地说，随着时间的推移而变化的定量数据。

优化 - 我们可以借助回归来优化业务流程。例如，商店经理可以创建一个统计模型来了解顾客到来的高峰时间。

纠错 - 在业务中，做出正确的决策与优化业务流程同样重要。回归可以帮助我们做出正确的决策，也可以纠正已经执行的决策。

经济学 - 它是经济学中最常用的工具。我们可以使用回归来预测供给、需求、消费、库存投资等。

金融 - 金融公司总是对最小化风险组合感兴趣，并希望了解影响客户的因素。所有这些都可以借助回归模型进行预测。