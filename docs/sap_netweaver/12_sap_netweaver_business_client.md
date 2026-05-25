# SAP NetWeaver - NW 业务客户端

* * *

**SAP NetWeaver Business Client** (NWBC) 是一个用于从单一平台访问所有应用程序的用户界面。您无需打开每个应用程序，并且无需在 SAP 登录或 Internet Explorer 中打开每个应用程序即可使用它。

您可以通过两种方式访问​​ NWBC -

## HTML 版 NWBC

可以使用 URL 打开，在这种情况下无需安装客户端工具。

URL 格式 - **http://applicationservername.com:8070/nwbc/~launch/?sapclient=800&sap-language=EN**

您必须在 URL 中输入详细信息才能登录 NWBC。需要以下信息：系统、客户端、用户、密码和语言，如以下屏幕截图所示。

![NWBC HTML](img/3daffe24b49c54e9ae7395ebcb8760ad.png) ![商业客户](img/db395abfecdb17686577693a96e10235.png)

## NWBC 桌面应用程序

在这种情况下，您需要安装 NWBC 桌面工具，并且必须添加 URL 和应用程序服务器详细信息。

![网威商务](img/28a3b5186133a394d665c70215b46a13.png) ![桌面应用程序](img/28c277e6807954e521bb9364e1aa1efb.png)

SAP NWBC 支持单点登录，因此对于业务用户和开发人员来说，这将是一个非常有用的工具，可以从单个平台执行所有必要的操作，因为无需在多个位置登录即可访问不同的应用程序。

**注**- 用户可以使用 SAP NetWeaver Business Client 和 SAP Front End GUI 客户端访问 SAP 系统。两者的使用取决于要求。如果用户只访问SAP系统，不使用基于Web的应用程序，则首选SAP GUI。

当用户同时拥有SAP系统和基于Web的应用程序时，建议使用NetWeaver Business Client。

## SAP GUI 和 NWBC 之间的主要区别

NWBC 和 SAP GUI 之间的主要区别在于访问 Web Dynpro (WD) 应用程序的方式。使用 SAP GUI，当您执行 WD 应用程序时，它会在浏览器中打开，而在 NWBC 上，如果该应用程序添加到您的角色，它会在 GUI 中打开，就像正常的 Dynpro 事务一样。

请注意，SAP NW Business Client 采用基于角色的访问。也就是说，当您使用 NWBC 登录到特定系统时，您将仅看到分配给您的角色中的那些事务，并且您在主页上看到的选项卡是根据分配的角色定义的。

### NWBC发布

NetWeaver Business Client 已发布 3 个版本：**NWBC 3.0、NWBC 3.5**和**NWBC 4.0**

要使用 NetWeaver Business Client 4.0，您还应该安装最新版本的 SAP GUI，即 SAP GUI 7.4。

NetWeaver Business Client 导航分为 4 部分，如以下屏幕截图所示 -

*   左侧导航面板
*   顶部的导航选项卡
*   画布工作区
*   导航选项卡上方的快速启动栏

![导航选项卡](img/abff653fb8adca6fa8ea3b1c66fb2b7d.png)

在启动板中，您可以执行高级搜索，不需要开发人员和用户记住完整的交易代码。您只需开始输入第一个字母，它就会为您提供建议。