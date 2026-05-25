# ArangoDB - 示例案例场景

在本章中，我们将考虑两个示例场景。这些示例更容易理解，并将帮助我们理解 ArangoDB 功能的工作方式。

为了演示 API，ArangoDB 预加载了一组易于理解的图表。有两种方法可以在 ArangoDB 中创建这些图的实例：

*   在 Web 界面的创建图形窗口中添加示例选项卡，
*   或者在 `arangosh` 中加载模块`@arangodb/graph-examples/example-graph`。

首先，让我们借助 Web 界面加载图表。为此，启动 Web 界面并单击**图表**选项卡。

![图形网络界面](img/4642477a2738cc330399f8844c003111.png)

**将出现“创建图表”**对话框。该向导包含两个选项卡 -**示例**和**图表**。图表**选项**卡默认打开；假设我们要创建一个新图，它将询问该图的名称和其他定义。

![图表 创建图表](img/8ea005be7c1db0ba01f2811bdf153f7b.png)

现在，我们将上传已经创建的图表。为此，我们将选择**“示例”**选项卡。

![上传创建的图表](img/f8ceae76575bee354c8cef2652ab6d73.png)

我们可以看到三个示例图。选择`Knows_Graph`并单击绿色按钮“创建”。

创建它们后，您可以在网络界面中检查它们 - 该界面用于创建下面的图片。

![图形创建图片](img/cf89ea3f5b8cc61ba5e9eea154bb3e8a.png)

## 知道图

现在让我们看看`Knows_Graph`是如何工作的。选择`Knows_Graph`，它将获取图形数据。

`Knows_Graph`由通过一个**已知的边集合**连接的一个**顶点集合**组成。它将包含五个人 Alice、Bob、Charlie、Dave 和 Eve 作为顶点。我们将有以下直接关系：

```
Alice knows Bob
Bob knows Charlie
Bob knows Dave
Eve knows Alice
Eve knows Bob
```

![知道图](img/d96a7db68b046acb2fbf656d497399cc.png)

如果单击一个节点（顶点），例如“bob”，它将显示 ID (`persons/bob`) 属性名称。

![Knows_Graph 顶点](img/8cee706a0f4302c2248e398b35f4f342.png)

单击任何边缘时，它将显示 ID (`knows/4590`) 属性。

![单击任意边显示 ID](img/6c009b0c2f5f4009d3edcf4990d2e2fd.png)

这就是我们创建它、检查它的顶点和边的方式。

让我们添加另一个图表，这次使用 `arangosh`。为此，我们需要在 ArangoDB 配置文件中包含另一个端点。

## 如何添加多个端点

打开配置文件：

```
# vim /etc/arangodb3/arangod.conf
```

添加另一个端点，如下面的终端屏幕截图所示。

![端点终端截图](img/a60226c0305aea96f3cb120fc61a6e04.png)

重新启动 ArangoDB：

```
# service arangodb3 restart
```

发射 `arangosh`：

```
# arangosh
Please specify a password:
_
__ _ _ __ __ _ _ __ __ _ ___ ___| |__
/ _` | '__/ _` | '_ \ / _` |/ _ \/ __| '_ \
| (_| | | | (_| | | | | (_| | (_) \__ \ | | |
\__,_|_| \__,_|_| |_|\__, |\___/|___/_| |_|
|___/
arangosh (ArangoDB 3.1.27 [linux] 64bit, using VPack 0.1.30, ICU 54.1, V8
5.0.71.39, OpenSSL 1.0.2g 1 Mar 2016)
Copyright (c) ArangoDB GmbH
Pretty printing values.
Connected to ArangoDB 'http+tcp://127.0.0.1:8529' version: 3.1.27
[server], database: '_system', username: 'root'
Please note that a new minor version '3.2.2' is available
Type 'tutorial' for a tutorial or 'help' to see common examples
127.0.0.1:8529@_system>
```

## 社交图谱

现在让我们了解什么是 `Social_Graph` 以及它是如何工作的。该图显示了一组人及其关系。

此示例将女性和男性作为两个顶点集合（`female` 和 `male`）中的顶点。边是关系边集合中它们的连接。我们已经描述了如何使用 `arangosh` 创建此图。读者可以解决它并探索它的属性，就像我们对 `Knows_Graph` 所做的那样。