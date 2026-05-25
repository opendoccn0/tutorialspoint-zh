# Amazon RDS - Oracle 数据库数据导入

将数据导入RDS oracle数据库或从中导出数据时，我们需要考虑所涉及数据的大小并使用适当的技术。我们用来连接AWS RDS oracle实例的`Sql Developer`工具可以用于导出和导入20MB左右的小量数据。但要导入TB级大小的数据，我们需要使用`oracle数据泵`。

## 使用 SQL Developer 导出数据

### 步骤1

连接到 AWS RDS Oracle 数据库后，选择“工具”和“数据库导出”。

![oracle_export_1.jpg](img/6df62f77648d7ff457eda4612e934e08.png)

### 第2步

下一步询问导出类型，我们将在其中决定导出格式。

![oracle_export_2.jpg](img/8a12fa8d0817be05134c6638568e412d.png)

### 步骤3

接下来我们决定要导出的数据库对象。

![oracle_export_3.jpg](img/6f76f13c0296bd61f76ab30d3c13c19f.png)

### 步骤4

我们可以进一步决定要导出的对象的名称。

![oracle_export_4.jpg](img/cf0493ff14d60112b6033eccb7b5cb20.png)

### 步骤5

我们可以进一步决定要导出的对象属性。

![oracle_export_5.jpg](img/57ad9d8adb4c97878258018d31a2c56d.png)

### 步骤6

最后我们得到摘要屏幕，我们可以在其中重新访问我们选择的对象。

![oracle_export_6.jpg](img/58a5b90b0f3c185121bc63d7d93c1f8b.png)

单击上述步骤的“完成”会将数据库导出到所选格式的文件中。

## 使用 SQL Developer 导入数据

与上面的导出步骤类似，我们可以选择使用“工具”菜单选项中的“数据库复制”命令导入数据库。