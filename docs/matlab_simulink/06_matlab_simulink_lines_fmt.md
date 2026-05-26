# MATLAB Simulink - 线

在上一章中，我们了解了`Simulink`库提供的不同类型的模块。在本章中，我们将了解线条。

线条用于用箭头连接块。每个块都有自己的输入和输出连接器。块之间的通信将借助线路进行。

让我们通过一个例子来理解这一点。从`Simulink`页面中选择一个空白模型，如下所示 -

![毛坯模型](img/b3f83bd25d068997de5e340f105db29c.png)

它将打开一个空白模型工作区，如下所示 -

![调试](img/5058961aa03fc92a8fcdb9f27727c4ca.png)

单击`Simulink Library`浏览器以拖动模型工作区中的一些模块。

![积木](img/6e2c32bc6077e7dcdcc7d891a736149a.png)

考虑在模型中，我们想要将两个给定数字相加。因此，让我们选择`Add`块、`Display`块和`Constant`块。

`Constant`块有1个输出连接器，`Add`块有2个输入连接器，`Display`块有1个输入连接器。您可以将链接从一个输出拖动到另一输入，如下所示。

这里，我们有两个常量，其值为 10 和 20。它们通过线连接到`Add`块。`Add`块通过一条线连接到`Display`。

![10](img/37344dce48c1357f0e7c3f2e5e133f67.png)

连接线路后，显示如下 -

![20](img/f4fd9d83d7c62f5ac37cc3d5b42f6e22.png)

现在单击`Run`以在`Display`块中查看结果。它将加上 10 + 20，在`Display`块中得到结果 30。

![跑步](img/e402236fb35b5dceeb719cc51b3c52bf.png)