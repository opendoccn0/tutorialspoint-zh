# jBPM5 - Eclipse 插件

## 安装先决条件

以下是安装 `jBPM` 插件的先决条件：

*   `Java 1.5`（或更高版本）`SE JDK`
*   `Eclipse 4.2` 或任何版本以及 `jBPM` 插件

由于 `jBPM` 是用 `Java` 编写的，因此我们将在本节中介绍如何添加所需的插件。考虑到大多数 `Java` 用户使用 `Eclipse`，让我们看看如何在 `Eclipse` 中添加 `jBPM` 插件。

## 下载与安装步骤

从以下链接下载二进制文件：[http://download.jboss.org/drools/release/5.3.0.Final/](http://download.jboss.org/drools/release/5.3.0.Final/)

看到这里的 `Drools` 时不要感到困惑。`jBPM` 使用相同的插件。如果您已经安装了 `Drools` 插件，那么您可以跳过安装步骤。

![下载二进制文件](img/89e2cc445f022d881707eab3ed8ef728.png)

将其解压到您的硬盘上。然后，启动 `Eclipse` 并转到“帮助”→“安装新软件”。

![安装新软件](img/62a070e9f1d7e3fb34fe88ea56523e49.png)

单击**添加存储库**：

![添加存储库](img/5a33ba8b7a3b3636acc6295054e3825c.png)

单击“**本地**”按钮，然后选择“`.../binaries/org.drools.updatesite`”（您在计算机上下载的位置）。

![可用软件](img/045cd33fde7e5190102f68599f53f066.png)

选择**Drools 和 jBPM**，然后单击**“下一步”**按钮。

![安装细节](img/004d5bdd4ac48660f46deda1eaa6db87.png)

再次单击“**下一步**”并选择“我接受许可协议的条款”，然后单击**“完成”**。软件安装开始：

![软件安装开始](img/adf084d6856964aeaab6ea13cf8ba7c5.png)

安装成功后，您将看到以下对话框：

![安装成功](img/f583053e3e4c877fd36b7418225a6373.png)

单击**“是”**。`Eclipse` 重新启动。现在，转到**Windows → 首选项 → Drools → Drools 流节点**。

![Drools 流节点](img/421799f9de912ff75924df1d28d1dfe2.png)

如果您能够看到如上图所示的节点，则证明插件已成功安装。现在我们准备编写我们的第一个 `jBPM` 程序。