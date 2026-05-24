# Ant-Eclipse 集成

* * *

如果您已经下载并安装了 Eclipse，那么您几乎不需要做任何事情就可以开始使用。Eclipse 预先捆绑了 Ant 插件，可供使用。

按照简单的步骤，将 Ant 集成到 Eclipse 中。

*   确保 build.xml 是 java 项目的一部分，并且不位于项目外部的位置。

*   通过以下方式启用 Ant View：**Window → Show View → Other → Ant → Ant**。

*   打开 Project Explorer，将 build.xml 拖到 Ant 视图中。

您的 Ant 视图看起来类似于下面给出的视图 -

![日食蚂蚁](img/62d2a28df4126cfbb103f114e1673959.png)

单击目标，build/clean/usage 将使用该目标运行 Ant。

点击“传真”将执行默认目标**-usage**。

Ant Eclipse 插件还附带了一个很好的编辑器，用于编辑 build.xml 文件。该编辑器了解 build.xml 架构，可以帮助您完成代码。

要使用 Ant 编辑器，请右键单击 build.xml（从 Project Explorer）并选择 Open with > Ant Editor。Ant 编辑器应该看起来类似于 -

![蚂蚁编辑器](img/362f057d11504dd22a76d4d66d66815d.png)

Ant 编辑器在右侧列出了目标。目标列表充当书签，允许您直接跳到编辑特定目标。