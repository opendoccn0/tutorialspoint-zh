# 设计工作室与 HANA 的连接

---

使用 `SAP Design Studio`，您可以创建新的分析应用程序。`SAP Design Studio` 提供了适合在 Web 浏览器中打开的预定义模板列表。

![网页浏览器](img/660810152770a7592af1e2e160acdcfd.png)

您可以使用不同的数据源（`SAP BW` 或 `SAP HANA`）创建分析应用程序。要连接到 `SAP HANA`，请使用现有的后端连接。导航至工具 → 首选项。

![分析应用](img/443a2808943a86895bc50d25169f0bc1.png)

在“首选项”窗口中，导航至“应用程序设计”选项卡→“后端连接”。

![后端连接](img/ed91537ecb9c920dcd6fe2c68bbf53e9.png)

## 如何创建新连接？

要使用 `HDB ODBC` 驱动程序创建与 `SAP HANA` 的新连接，请单击图标添加连接。

![创建新连接](img/48226edee0113dd39b34819d46ba2cea.png)

在 `ODBC` 数据源管理器中，转到系统 `DSN` → 单击添加。

![系统DSN](img/01de8373a5df7ff53c7dd0323e4e018d.png)

在新窗口中，搜索 `HDB ODBC` 数据库驱动程序。安装 `SAP HANA` 客户端时会安装这些驱动程序。单击完成按钮。

![SAP客户端](img/0293f9f0dff3e8d428a9466fa170aa53.png)

在新窗口中，输入 `HANA` 系统的以下详细信息。

*   `HANA` 主机名
*   端口号/实例号（`3xx15`，`xx`-实例号）
*   用于身份验证的用户名和密码，然后单击“确定”

![HANA 主机名](img/56396aa2feadecb27f899a6bdeadd63a.png)

要执行连接检查，请单击“连接”按钮→“连接成功”。要查看新连接，请单击重新加载连接。要使用该连接，您可能需要重新打开 `Design Studio`。

![设计工作室](img/37a742cd1a76f9a2211f0028646e8f5a.png)