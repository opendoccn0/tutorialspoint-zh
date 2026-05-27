# Splunk - 查找

在搜索查询的结果中，我们有时会得到可能无法清楚传达字段含义的值。例如，我们可能会得到一个以数字结果形式列出产品 id 值的字段。这些数字无法让我们了解它是什么类型的产品。但是，如果我们列出产品名称和产品 ID，就会得到一份很好的报告，让我们了解搜索结果的含义。

这种使用两个数据集中的相同值将一个字段的值链接到另一个数据集中同名的字段的过程称为查找过程。优点是，我们从两个不同的数据集中检索相关值。

## 创建和使用查找文件的步骤

为了在数据集中成功创建查找字段，我们需要遵循以下步骤。

### 创建查找文件

我们考虑主机为 web_application 的数据集，并查看 `productid` 字段。该字段只是一个数字，但我们希望产品名称能够反映在我们的查询结果集中。我们创建一个包含以下详细信息的查找文件。在这里，我们将第一个字段的名称保留为 `productid`，它与我们要从数据集中使用的字段相同。

```
productId,productdescription
WC-SH-G04,Tablets
DB-SG-G01,PCs
DC-SG-G02,MobilePhones
SC-MG-G10,Wearables 
WSC-MG-G10,Usb Light
GT-SC-G01,Battery
SF-BVS-G01,Hard Drive
```

### 添加查找文件

接下来，我们使用“设置”屏幕将查找文件添加到 Splunk 环境，如下所示：

![抬头](img/e6b0a33394beff8b2659a3b77ba4d8d7.png)

选择查找后，我们将看到一个用于创建和配置查找的屏幕。我们选择查找表文件，如下所示：

![抬头](img/bd50c9be604962bd7c5799019c4ee8c5.png)

我们浏览并选择文件 `productidvals.csv` 作为要上传的查找文件，并选择搜索作为目标应用程序。我们还保留相同的目标文件名。

![抬头](img/665791cbc480bce19817addb2f350e20.png)

单击“保存”按钮后，文件将作为查找文件保存到 Splunk 存储库中。

### 创建查找定义

为了使搜索查询能够从我们刚刚上传的查找文件中查找值，我们需要创建一个查找定义。我们通过再次转到 `Settings → Lookups → Lookup Definition → Add New` 来完成此操作。

![抬头](img/b2c5b323beea6885e9bfb7320dac6226.png)

接下来，我们通过转到 `Settings → Lookups → Lookup Definition` 检查添加的查找定义的可用性。

![抬头](img/d5505768fbdb4fb475e92b98fefc6ece.png)

### 选择查找字段

接下来，我们需要为搜索查询选择查找字段。这是我通过 `New search → All Fields` 完成的。然后选中 `productid` 复选框，这也会自动从查找文件中添加 `productdescription` 字段。

![抬头](img/08bd66130888b708d51002ef01823017.png)

### 使用查找字段

现在我们在搜索查询中使用“查找”字段，如下所示。可视化显示带有 `productdescription` 字段而不是 `productid` 的结果。

![抬头](img/35526c2f78c2760bb92aa149781bca26.png)