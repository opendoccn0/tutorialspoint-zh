# HANA 优化的 InfoCube

* * *

当您在 HANA 上使用 SAP BW 时，您可以将现有 InfoCube 创建为**HANA 优化 InfoCube**。当 InfoCube 移动到 HANA 数据库时，它们将成为基于列的表，并且就像**BWA 索引 InfoCube**一样。

当使用 SAP HANA 优化的 InfoCube 时，特征和关键指标将分配给维度。为了提高系统性能，在事实表中使用代理 ID (SID)。

当您将标准 InfoCube 转换为 HANA 优化 InfoCube 时，布局会在转换时发生变化，并且必须手动调整。

要查看BW系统中的InfoCube，可以使用**Transaction：LISTSCHEMA**

![查看信息立方体](img/c864a79d38439bcf8862376d3000a807.png)

您可以选择 InfoCube 并检查各种维度表。选择 InfoCube 类型 -

*   聚合立方体
*   标准信息立方体

![选择信息立方体](img/9adfb7fad7a230e0c6cacf7564f47a8a.png)

![信息立方体](img/7f6c0f0b5714c23d3794d7c3a9df39a7.png)

![调用架构查看器](img/29f033b25a0375b2569196fd79b9660d.png)

有两种方法可以将标准 InfoCube 转换为 HANA 优化的 InfoCube。

进入InfoCube并单击 打开编辑屏幕。选择转换为 SAP HANA 优化复选框。您还可以在 InfoCube 属性 → 子类型下检查此属性。打开InfoCube，您可以看到子类型为HANA优化的InfoCube。

![信息立方属性](img/faffcab8ea47af0ab30fd8baa4567028.png)

您还可以在BW系统中调用**事务RSMIGRHANADB**。此事务将直接打开将对象转换为HANA优化对象的屏幕。

![通话交易](img/bdba79d7af19c1da776b93e3eb6587f1.png)

您可以选择对象类型并输入对象的名称。在以下屏幕中，我选择了一个标准 InfoCube 来转换为 HANA 优化 InfoCube。

您还可以选择一个选项来查看转换后的日志。

![选择选项](img/571580bc53bce1b3ae9742a0785afa06.png)

当所选对象已经是 HANA 优化对象或转换完成时，您将收到如下屏幕截图所示的消息。

![选定的对象](img/0c588f0b02462fdf2b814254ff38eb49.png)