# 亚马逊网络服务 - Redshift

`Amazon Redshift`是一项完全托管的云数据仓库服务。其数据集范围从数百 GB 到 PB。创建数据仓库的初始过程是启动一组称为`节点`的计算资源，这些资源被组织成称为`集群`的组。之后您可以处理您的查询。

## 如何设置 Amazon Redshift？

以下是设置 Amazon Redshift 的步骤。

### 步骤 1 - 启动 Redshift 集群

使用以下步骤登录并启动 Redshift 集群。

*   登录 AWS 管理控制台并使用以下链接打开 Amazon Redshift 控制台 - [https://console.aws.amazon.com/redshift/](https://console.aws.amazon.com/redshift/)
*   使用屏幕右上角的区域菜单选择要创建集群的区域。
*   单击`启动集群`按钮。

![启动集群](img/a292c8d812e37d321a4c48d98b67acd5.png)

*   将打开“集群详细信息”页面。提供所需的详细信息，然后单击`继续`按钮直到审核页面。

![集群详细信息](img/dc578d897c6b46752b46fc0334b5a6d5.png)

*   将打开确认页面。单击`关闭`按钮完成，以便集群在集群列表中可见。

![集群关闭](img/beaf56dc19bc088048885d5b949c4231.png)

*   选择列表中的集群并查看集群状态信息。该页面将显示集群状态。

![集群状态](img/bf2aa266f1fa7862bf6e79c2a331b1fa.png)

### 步骤 2 - 配置安全组

配置安全组以授权客户端连接到集群。授权访问`Redshift`取决于客户端是否授权`EC2`实例。

按照以下步骤操作 `EC2-VPC` 平台上的安全组。

*   打开 Amazon Redshift 控制台并单击导航窗格上的`集群`。
*   选择所需的集群。其“配置”选项卡打开。

![雪犁](img/31772630d7c3863f7c15fa43954796ad.png)

*   单击`安全组`。
*   安全组页面打开后，单击`入站`选项卡。

![安全组](img/caa414bdf1aa674edf482575cca3ab46.png)

*   单击`编辑`按钮。如下所示设置字段，然后单击“保存”按钮。
    *   **类型** - `自定义 TCP 规则`。
    *   **协议** - `TCP`。
    *   **端口范围** - 键入启动集群时使用的相同端口号。`Amazon Redshift` 的默认端口为 `5439`。
    *   **源** - 选择`自定义 IP`，然后键入 `0.0.0.0/0`。

![编辑入站规则](img/450d69696789c7a8c416b84f06e466a3.png)

### 步骤 3 - 连接到 Redshift 集群

有两种方法可以连接到 `Redshift` 集群：直接连接或通过 `SSL` 连接。

以下是直接连接的步骤。

*   使用`SQL`客户端工具连接集群。它支持与 `PostgreSQL JDBC` 或 `ODBC` 驱动程序兼容的 `SQL` 客户端工具。
    *   使用以下链接下载 - **JDBC** [https://jdbc.postgresql.org/download/postgresql-8.4-703.jdbc4.jar](https://jdbc.postgresql.org/download/postgresql-8.4-703.jdbc4.jar)
    *   **64 位计算机的 ODBC** [https://ftp.postgresql.org/pub/odbc/versions/msi/psqlodbc_08_04_0200.zip](https://ftp.postgresql.org/pub/odbc/versions/msi/psqlodbc_08_04_0200.zip) 或 [http://ftp.postgresql.org/pub/odbc/versions/msi/psqlodbc_09_00_0101x64.zip](http://ftp.postgresql.org/pub/odbc/versions/msi/psqlodbc_09_00_0101x64.zip)

*   使用以下步骤获取连接字符串。
    *   打开 Amazon Redshift 控制台并在导航窗格中选择`集群`。
    *   选择所需的集群并单击“配置”选项卡。
    *   将打开一个页面，如以下屏幕截图所示，其中包含“集群数据库属性”下的 `JDBC URL`。复制网址。

![簇](img/2d371465a483877e69b3f5c711adb95f.png)

*   使用以下步骤将集群与 `SQL Workbench/J` 连接。
    *   打开 `SQL Workbench/J`。
    *   选择`文件`并单击“连接”窗口。
    *   选择`创建新的连接配置文件`并填写所需的详细信息，例如名称等。
    *   单击“管理驱动程序”，将打开“管理驱动程序”对话框。
    *   单击`创建新条目`按钮并填写所需的详细信息。

![管理司机](img/3279066c6e55a8743cb46952e22bbb0e.png)

*   单击文件夹图标并导航到驱动程序位置。最后，单击“打开”按钮。

![红移](img/c47fb85f08e8bcc0900eb156a308dd4c.png)

*   将“类名”框和“示例 URL”框留空。单击“确定”。
*   从列表中选择驱动程序。
*   在 `URL` 字段中，粘贴复制的 `JDBC URL`。
*   在各自的字段中输入用户名和密码。
*   选择`自动提交`框并单击`保存配置文件列表`。

![选择连接配置文件](img/db8c9fe67dee744b7deb78939f577ee9.png)

## 亚马逊红移的特点

以下是 `Amazon Redshift` 的功能：

*   **支持 VPC** - 用户可以在`VPC`内启动`Redshift`并通过虚拟网络环境控制对集群的访问。
*   **加密** - 在 `Redshift` 中创建表时可以对存储在 `Redshift` 中的数据进行加密和配置。
*   **SSL** - `SSL` 加密用于加密客户端和 `Redshift` 之间的连接。
*   **可扩展** - 只需单击几下，即可根据要求轻松扩展 `Redshift` 数据仓库中的节点数量。它还允许在不损失性能的情况下扩展存储容量。
*   **经济高效** - `Amazon Redshift` 是传统数据仓库实践的经济高效替代方案。没有前期成本，没有长期承诺和按需定价结构。