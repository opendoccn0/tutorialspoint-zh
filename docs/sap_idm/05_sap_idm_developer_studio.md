# SAP IDM - 开发人员工作室

* * *

SAP IDM Developer Studio 是一个基于 Eclipsed 的插件，用于配置身份管理解决方案。这是一个基于客户端的工具，必须安装在每个开发人员或管理员系统上。要启用身份管理开发人员工作室，请从 Eclipse 用户界面导航到“帮助”->“安装新软件”。

![安装新软件](img/c02869b6e585eb08ad5e88d371ad403f.png)

接下来是提供可从中获取插件的存储库站点。单击“添加...”，如下面的屏幕截图所示 -

![存储库站点](img/40f7e911775202b829752b84ec3677d6.png)

这将打开“添加存储库”对话框，传递名称，例如“SAP Identity Management Developer Studio：”，并在位置字段下传递 Identity Management Developer Studio 插件的 URL。为 Eclipse Oxygen (4.7)提供此 URL [https://tools.hana.ondemand.com/oxygen -> 确定。](https://tools.hana.ondemand.com/oxygen)

展开 SAP Identity Management Tools 时，选择 SAP Identity Management Developer Studio 复选框，然后单击下一步。

![SAP 身份管理工具](img/23156287f614942b71546cb5b26631a7.png)

## 配置 SAP IdM Developer Studio

在 SAP IDM Developer studio 中，您可以添加与 IDM 数据库的连接。您需要传递以下详细信息 -

*   应用服务器名称

*   港口

*   数据源

在“首选项”->“连接”->“单击+号”下。

![优先](img/2d299288de65845668b25021ed726928.png)

提供所需的信息并单击“确定”以添加数据库。添加数据库后，您可以展开并查看树视图。

![添加数据库](img/bab848e78fe91ebcc7bb1ddbb311eba7.png)