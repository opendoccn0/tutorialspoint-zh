# SAP Design Studio - 导出数据

* * *

我们在 SAP Design Studio Editor 中有一个交叉表，我们希望将**数据从交叉表导出到 Microsoft Excel**。将基本组件中的按钮添加到编辑器，如以下屏幕截图所示。

![添加按钮](img/ee5c09ba5377d628e8194e44465e2418.png)

在“显示”下，添加“文本 -**导出到 Excel”**。

![导出到 Excel](img/7f378feaec828b296d5fffec30544a3d.png)

转到“事件”并添加脚本，如以下屏幕截图所示。

![脚本编辑器](img/65587d9012afc65f957fa8f48d827eed.png)

## 导出到 Excel 的脚本

```
APPLICATION.export(ExportType.EXCEL_xlsx,[(CROSSTAB_1)]); 

```

![要导出的脚本](img/d000f2174b55158cf58f8173fd08e8f3.png)

现在使用顶部的箭头标记执行应用程序。运行后，单击“导出到 Excel”。

![执行](img/16df8b77b09e1c06acbb49ea80568aab.png)

![分析应用](img/33b5b45a0f2396fdb25e102083c843ec.png)

![打开点击](img/f4ca9c6baac97411696a58f111ce085e.png)

单击“打开”或“保存”以打开 Excel 工作表或将工作表保存到您的系统。

![Excel 工作表](img/8dea9455308374526db94d5792c12a37.png)