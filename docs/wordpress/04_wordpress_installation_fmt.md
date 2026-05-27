# WordPress - 安装

## WordPress 的系统要求

*   **数据库**：`MySQL 5.0+`
*   **网络服务器**：
    *   `WAMP`（Windows）
    *   `LAMP`（Linux）
    *   `XAMPP`（多平台）
    *   `MAMP`（Macintosh）
*   **操作系统**：跨平台
*   **浏览器支持**：`IE` (Internet Explorer 8+)、`Firefox`、`Google Chrome`、`Safari`、`Opera`
*   **PHP 兼容性**：`PHP 5.2+`

## 下载 WordPress

当您打开链接 [https://wordpress.org/download/](https://wordpress.org/download/) 时，您将看到如下快照所示的屏幕：

![WordPress安装](img/c8ff0a444112fbede1a243f39a7e0fa1.png)

## 创建商店数据库

*   WordPress 需要 `MySQL` 数据库。因此，使用用户/密码创建一个新的空数据库（例如，用户为“root”，密码为“root”，或者您可以根据自己的方便进行设置）。
*   然后，您可以继续进一步讨论的安装过程。

## 设置向导

将 WordPress 设置到您的系统中非常容易。以下步骤描述了如何在系统上本地设置 WordPress。

**步骤 (1)** - 解压下载的 WordPress 文件夹并将其上传到您的 Web 服务器或本地主机。

**步骤 (2)** - 打开浏览器并导航到 WordPress 文件路径，然后您将看到 WordPress 安装程序的第一个屏幕，如下图所示。在我们的例子中，路径是`localhost/< Your_wordpress_folder >`。

![WordPress安装](img/98cf862c4115f04f4125a25678573f71.png)

选择您的 WordPress 语言，然后单击**“继续”**。

**步骤 (3)** - 在此步骤中，您可以在继续安装 WordPress 之前查看数据库所需的信息。

![WordPress安装](img/4e9d7bf2743e0ed62c742cd7e4a0718c.png)

点击**我们走吧！**

**步骤 (4)** - 在这里，您必须输入有关 `MySQL` 数据库的信息，如以下屏幕中所述。

![WordPress安装](img/8f53c9ce706d3204dd3df7b6f3e07fea.png)

*   **数据库名称** - 输入您在 WordPress 的 `MySQL` 数据库中创建的数据库名称。
*   **用户名** - 输入 `MySQL` 数据库的用户名。
*   **密码** - 输入您为 `MySQL` 数据库设置的密码。
*   **数据库主机** - 写入主机名，默认情况下为 `localhost`。
*   **表前缀** - 用于在数据库表中添加前缀，这有助于在同一数据库上运行多个站点。它采用默认值。

填写完所有信息后，单击**“提交”**按钮。

**步骤 (5)** - WordPress 检查数据库设置并为您提供确认屏幕，如以下快照所示。

![WordPress安装](img/48bd4f096427c22f1e5c2f0129319f1c.png)

单击**运行安装**

**步骤 (6)** - 输入管理信息。

![WordPress安装](img/3a4441c15f7c307645b0287818c70acb.png)

它包含以下字段：

*   **站点标题** - 输入您要在 WordPress 中创建的站点的名称。
*   **用户名** - 在登录 WordPress 时根据您的选择输入用户名。
*   **密码两次** - 输入密码两次以保护您的网站。
*   **您的电子邮件** - 输入您的电子邮件地址，这有助于恢复密码或任何更新。
*   **隐私** - 它允许搜索引擎在选中复选框后索引该网站。

填写完所有信息后，单击**“安装 WordPress”**按钮。

**步骤 (7)** - 安装成功后，您将看到表示成功的屏幕，如下所示。

![WordPress安装](img/d55ac7b98db9aad2acd177478bd0b6c4.png)

您可以查看 WordPress 中添加的用户名和密码详细信息。

单击**登录**按钮。

**步骤 (8)** - 单击登录后，您将获得 WordPress 管理面板，如下图所示。

![WordPress安装](img/bea9251aba595b4246d68817597aac19.png)

输入您在安装过程中提到的用户名和密码（如步骤 6 所示），然后单击**“登录”**按钮。