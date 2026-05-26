# MATLAB Simulink - 逻辑门模型

* * *

在本章中，让我们了解如何构建演示逻辑门的模型。例如，`OR`、`AND`、`XOR` 等门。

打开 `Simulink` 并打开一个空白模型，如下所示 -

![模板](img/b6b722ba8470118cf7b1ea515ec3dde2.png)

单击空白模型并选择 `Simulink` 库，如下所示 -

![SL](img/99a8ee9242cb5b06552dc230cbbadc66.png)

让我们选择要构建“或”门的块。我们需要两个 `Constant` 块作为输入，一个 `Logical Operator` 块和一个 `Display` 块。

`Constant` 和 `Logical Operator` 块将从常用块库中获取。选择块并拖动到模型中，或者只需在模型中输入块的名称并选择块，如下所示 -

![恒定斜坡](img/04fc42d16f422d90dbb27624838774cb.png)

选择 `Constant` 块，我们需要两个 `Constant` 块，一个 `Logical Operator` 和一个 `Constant`。

这些块将如下所示 -

![和](img/a0137743078407556b9a85c18407f339.png)

右键单击 `Logical Operator` 块，它将显示块参数，如下所示 -

![逻辑运算符](img/64b890b19418281f786030002e8b3087.png)

通过 `Logical Operator`，您可以使用 `AND`、`OR`、`NAND`、`NOR`、`XOR`、`NXOR` 和 `NOT` 门。现在我们要选择“或”门。

![或操作员](img/eeea448c633784fb51ccb63ee8ce63fd.png)

现在连接线，模型将如下所示 -

![线路](img/dc7cc2b7fcdbad699ebb3b2c45f72dda.png)

对于“或”门，如果输入为 `1,1`，则输出将为 `1`。如果输入为 `0,0`，则输出将为 `0`。现在，常数的值为 `1,1`。让我们运行模型来查看输出，如下所示 -

![或门](img/cc35cd0c06cd01f4e6b0109c366a6722.png)

我们可以在 `Display` 块中看到显示的输出为 `1`。现在让我们将常量值更改为 `0`。右键单击 `Constant` 块并更改值，如下所示 -

![显示块](img/efe55da590c38a95cef93834c5bca78a.png)

将 `constant` 的值更改为 `0` 后，运行模型时输出将变为 `0`。输出如下所示 -

![二氧化碳](img/eedcb023d44159f4b003e6d9a3874c7c.png)

现在让我们将常数值更改为 `0,1` 并查看输出 -

![C01](img/1947c7f4ecee5019e2d3e1225170fead.png)

当值为 `1,0` 时，显示如下 -

![二氧化碳](img/ff29570d84d92b2ee8212ca494f2b55e.png)

同样，您可以设计与门和其他门。