# Impala - 显示表

**Impala中的`show tables`**语句用于获取当前数据库中所有现有表的列表。

## 例子

**以下是`show tables`**语句的示例。**如果要获取特定数据库中的表列表，首先，将上下文更改为所需的数据库，并使用`show tables`**语句获取其中的表列表，如下所示。

```
[quickstart.cloudera:21000] > use my_db; 
Query: use my_db
[quickstart.cloudera:21000] > show tables;
```

执行上述查询时，Impala 会获取指定数据库中所有表的列表并显示如下。

```
Query: show tables 
+-----------+ 
| name      | 
+-----------+ 
| customers | 
| employee  | 
+-----------+ 
Fetched 2 row(s) in 0.10s
```

## 使用 Hue 列出表格

打开 impala 查询编辑器，选择上下文**`my_db`**并在其中键入**`show tables`**语句，然后单击执行按钮，如以下屏幕截图所示。

![列出表格](img/821abcccde067a56d34098b82fa6f260.png)

执行查询后，如果向下滚动并选择**“结果”**选项卡，您可以看到如下所示的表列表。

![列出表格结果](img/7d69c872d8f2615b4a9690414c8fa558.png)