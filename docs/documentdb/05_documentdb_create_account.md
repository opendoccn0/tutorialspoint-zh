# DocumentDB - 创建帐户

* * *

要使用 Microsoft Azure DocumentDB，您必须创建 DocumentDB 帐户。在本章中，我们将使用 Azure 门户创建一个 DocumentDB 帐户。

**步骤 1** - 如果您已经有 Azure 订阅，请登录在线[https://portal.azure.com](https://portal.azure.com)，否则您需要先登录。

您将看到主仪表板。它是完全可定制的，因此您可以按照自己喜欢的方式排列这些图块、调整它们的大小、添加和删除经常使用或不再执行的操作的图块。

![仪表板](img/d7a361a7a795f6c17ae5d10ce1e1c8b6.png)

**步骤 2** - 选择页面左上角的“新建”选项。

![选择新选项](img/9ae0f1aac31cafa1f51778b57eb3db24.png)

**步骤 3** - 现在选择数据 + 存储 > Azure DocumentDB 选项，您将看到以下“新建 DocumentDB 帐户”部分。

![Azure 文档数据库](img/daf2e6d4d77bf4950fe8aa3494c738f1.png)

我们需要提供一个全球唯一的名称 (ID)，它与 ​​.documents.azure.com 结合起来，成为我们 DocumentDB 帐户的可公开寻址的端点。我们在该帐户下创建的所有数据库都可以使用此端点通过互联网访问。

**步骤 4** - 我们将其命名为 azuredocdbdemo 并单击资源组 → new_resource。

![资源组](img/1d38cc905d0f97f042cabd22d40d672f.png)

**步骤 5** - 选择位置，即您希望托管此帐户的 Microsoft 数据中心。选择位置并选择您所在的区域。

![选择位置](img/2514354b4e1e90f191ee031b20147d0e.png)

**步骤 6** - 选中“固定到仪表板”复选框，然后继续并单击“创建”按钮。

![创建按钮](img/85375682b1d4f9c4f4629afa5acec499.png)

您可以看到该图块已添加到仪表板中，它让我们知道该帐户正在创建。实际上，在 DocumentDB 分配端点、配置副本并在后台执行其他工作时，为新帐户进行设置可能需要几分钟的时间。

完成后，您将看到仪表板。

![账户仪表板](img/95871ea7b8e22c414edf72c0b3fefe88.png)

**步骤 7** - 现在单击创建的 DocumentDB 帐户，您将看到如下图所示的详细屏幕。

![创建文档数据库](img/f3117dbc1ba50048a908703bcd94dfaa.png)