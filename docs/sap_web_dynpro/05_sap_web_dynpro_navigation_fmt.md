# SAP Web Dynpro - 导航

* * *

在 Web Dynpro 应用程序中，您可以使用插件从一个视图导航到另一视图。

运行 T-code - `SE 80` 并创建一个简单的 Web Dynpro 组件 -

![网页组件](img/4e71f3c598aec9674d09736ac8a1c42d.png)

我们创建了一个具有两个节点和两个视图的 Web Dynpro 组件。

`VIEW_DISPLAY` 以表格格式显示输出，`VIEW_MAIN` 执行搜索参数。在 `VIEW_MAIN` 中，您已配置搜索布局，而 `VIEW_DISPLAY` 包含显示布局。

![查看主要内容](img/aea809e945d412829c79fc0f3ab7c4ac.png)

在 `VIEW_MAIN` 中，您已将入站插头 `IN_MAIN` 和 `OUT_FROM_MAIN` 配置为出站插头。同样，为 `VIEW_DISPLAY` 创建入站和出站插头。

![入站插头](img/08dae04bbe6deda383749ee549f449cf.png)

## 如何创建新视图？

**步骤 1** - 单击对象树中的组件并转到上下文菜单，如以下屏幕截图所示 -

![对象导航器步骤 1](img/d8392e6c87753f813bd801518404372c.png)

**步骤 2** - 输入视图名称并单击勾号。

![进入查看](img/5f0586176ec4d17a8d07a21890c8f450.png)