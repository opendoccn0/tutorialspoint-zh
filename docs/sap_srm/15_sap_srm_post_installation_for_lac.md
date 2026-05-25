# SAP SRM - LAC 安装后

* * *

在 SAP SRM 中，实时拍卖驾驶舱允许您在实时场景中执行拍卖。正如前面章节中所讨论的，您可以将 RFx 转换为实时拍卖，或者可以在 SRM 门户中创建新的拍卖。如前所述，Live Auction Cockpit 在 Java 和 ABAP 中均可用。

LAC 作为 SAP SRM 与 SAP NetWeaver Java 应用程序服务器（J2EE 引擎）整体安装的一部分进行部署。如果您将 SRM ABAP 系统和 J2EE 引擎安装在同一台计算机上，则根据需要，ABAP 后端系统是默认数据源。但是，如果您将 J2EE 引擎安装在单独的计算机上，则必须更改默认设置并选择 SRM ABAP 后端作为 J2EE 引擎的数据源。

可以使用以下部署选项 -

*   Java Web 服务器上的实时拍卖驾驶舱

*   ABAP Web 服务器上的实时拍卖驾驶舱

*   供应商自助服务中 Java Web 服务器上的实时拍卖驾驶舱

*   供应商自助服务中 ABAP Web 服务器上的实时拍卖驾驶舱

为了便于定制，Live Auction Cockpit 小程序的资源文件与 Web 应用程序本身分开打包。为了让 applet 检索其资源，Web 服务器必须使资源文件可以通过 HTTP 进行访问。这是通过为包含资源的目录创建 Web 别名来实现的。如果没有此别名，小程序将无法正确加载。

要定义 Web 别名，请转到 SAP NetWeaver。

您应该具有 NetWeaver 管理的管理员权限。

![NetWeaver 管理](img/600d338589c60e112e4d31f3554cfcb0.png)

转到配置 → 基础设施 → Java HTTP 提供程序配置 → 别名。单击添加别名 → 输入名称和路径，然后单击**保存**按钮。