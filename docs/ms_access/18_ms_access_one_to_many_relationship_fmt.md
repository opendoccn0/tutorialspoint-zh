# MS Access - 一对多关系

绝大多数关系很可能是一对多关系，其中一个表中的一条记录有可能与另一个表中的许多记录相关。

创建一对多关系的过程与创建一对一关系的过程完全相同。

![一对多](img/bdc69fc0c9fbdf5ee9996d8ac7b39de4.png)

首先，我们通过单击`设计`选项卡上的`清除布局`选项来清除布局。

![数据库工具](img/29b893838e43e9adc9cc60048fbaff6b.png)

我们将首先添加另一个表`tblTasks`，如下面的屏幕截图所示。

![任务表](img/d3bbb2801cfefcc07a7d298235efc2e5.png)

单击`保存`图标并输入`tblTasks`作为表名称，然后转到`关系`视图。

![任务关系](img/3928edbbcb6de5850838d1c43e8a7a20.png)

单击`显示表`选项。

![显示表任务](img/86daa566d3ab0a1896d5f8238db4c3bd.png)

添加`tblProjects`和`tblTasks`并关闭`显示表`对话框。

![添加项目](img/53f2234781133719f0218e7444614818.png)

我们可以再次运行相同的过程来关联这些表。单击并按住`tblProjects`中的`ProjectID`，然后将其一直拖动到`tblTasks`中的`ProjectID`。此外，当您释放鼠标时，会弹出一个关系窗口。

![项目编号](img/dd0b252eaab51ebdd083fae914ca27d1.png)

单击创建按钮。我们现在已经建立了一种非常简单的关系。

![已建立关系](img/b1462a8908f80a5ea5277467f1b0b498.png)