# QlikView - Excel 文件

* * *

QlikView 接受 Excel 电子表格，通过简单的拖放操作进行数据分析。您需要打开QlikView主窗口并将excel文件拖放到界面中。它将自动创建显示 Excel 数据的工作表。

### 选择 Excel 文件

保持 QlikView 主窗口打开并浏览您要使用的 Excel 文件。

![1_excel_load_data_drag](img/7269f7e2248671a8f0eed72d031a7ee8.png)

### 选择数据源

将 Excel 文件拖放到主窗口后，将出现文件向导。文件类型已选择为 Excel。在**“标签”**下，选择**“嵌入标签”**。单击“下一步”继续。

![2_excel_文件_向导](img/9f403d0ed134746b11b38dd84dec00ef.png)

### 加载脚本

将出现加载脚本，其中显示将数据加载到 QlikView 文档中的命令。该命令可以编辑。

![3_excel_load_脚本](img/7fafe6f3526b86fd045cddc7fa28e4f4.png)

现在，Excel 向导提示以 *.qvw 文件扩展名的形式保存文件。它要求您选择需要保存文件的位置。单击“下一步”继续。现在是时候查看从 Excel 文件加载的数据了。我们使用**Table Box**工作表对象来显示此数据。

### 创建表格框

表**框**是一个工作表对象，用于将可用数据显示为表格。它是从菜单**Layout → New Sheet Object → Table Box**调用的。

![4_表框_选项](img/fdbcba97fd9191f7aefa572dea61f201.png)

单击下一步后，我们可以选择从表框中选择字段。您可以使用**升级或降级**按钮重新排列字段。

![5_表框_字段](img/4cf8fed719a06214f9e23c4da898e081.png)

### 表框数据

完成上述步骤后，将出现“表格框工作表对象”，其中显示从 Excel 文件读取的数据。

![6_table_box_结果](img/20eae83092153d2d337614265db87837.png)