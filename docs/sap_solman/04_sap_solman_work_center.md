# SAP Solman - 工作中心

* * *

要执行角色特定的功能，您可以使用 SAP Solution Manager 中的工作中心。工作中心是允许您访问角色特定选项的工作环境。您可以根据分配的角色访问不同的选项，例如警报、通知、消息和报告。

工作中心在 SAP Solution Manager 下提供了一组工具来管理完整的 IT 生命周期。工作中心执行不同的技术操作，例如系统架构管理、系统管理、系统监控、基于项目的工作中心和 IT 服务管理工作中心。

SAP Solution Manager 7.1 中可用的工作中心是 -

*   我的家
*   实施与升级
*   解决方案文档助理
*   业务流程操作
*   职位管理
*   根本原因分析
*   数据量管理
*   SAP 解决方案管理器管理
*   更换管理层
*   测试管理
*   事件管理
*   SAP 参与和服务交付
*   技术管理
*   系统监控
*   技术监控
*   解决方案管理器配置

当您登录 SAP Solution Manager Work Center 时，您可以在顶部看到以下选项 -

*   我的家
*   实施/升级
*   解决方案经理管理
*   技术管理
*   系统监控

要访问任何工作中心，您应该被授权访问该工作中心，这意味着该工作中心应分配给您。

**步骤 1** - 要运行工作中心主屏幕，请使用 T 代码：**SOLMAN_WORKCENTER**

![索尔曼工作中心](img/12a0bdcf0d59717e3f6b8b9f1103a938.png)

**步骤 2** - 要启动您被授权的所有工作中心，您可以使用以下事务。例如，

在 Windows 版 SAP GUI 中，您可以运行事务 SM_WORKCENTER。

![SM工作中心](img/faafaf23efd270cf1908474a436301f0.png)

当您调用事务时，用于调用 Web Dynpro 应用程序的 URL 具有以下格式 -

**http://<主机>:<端口>/sap/bc/webdynpro/sap/ags_workcenter?saplanguage=EN**

### 例子

输入 URL - [http://eh5.renterpserver.com:8064](http://eh5.renterpserver.com:8064/sap/bc/webdynpro/sap/ags_workcenter?saplanguage=EN)

![示例网址](img/c690ff7f58ab978655019043b301e729.png)

您还可以直接按照 Web Dynpro 应用程序启动单独的工作中心。

要打开事件管理工作中心，您可以使用 URL -

**http://<host>:<port>/sap/bc/webdynpro/sap/ags_work_incident_man?saplanguage=EN</port></host>**

您可以查看 SAP Solman 下可用的所有工作中心。

![所有工作中心](img/1b06e2914f44207deebc564b114edf0e.png) ![索尔曼分配](img/332533cbaf2aa425f3a2179813fdee86.png)

**注**- 在 SAP Solman 中，可以为一名用户分配一个或多个角色。在 SAP Solman 中，您可以为某个角色分配一个或多个工作中心。

请看以下两个屏幕截图。**在这里您可以看到使用 Transaction- SOLMAN_WORKCENTER**的工作中心和使用 Web 浏览器的工作中心：服务**AGS_WORKCENTER**之间的区别。

![SAP 解决方案工作中心](img/a7e164707c1f06273b2491804a5314bf.png)

两个工作中心的功能区不同，突出显示如下所示。

![丝带 SAP](img/4ea08e9413c95f5c18a4028d3621708f.png)

## 我的家庭工作中心

在 SAP Solution Manager 中，要访问 My Home Work Center，您应该获得 My Home 的授权。使用**我的家庭**工作中心，您可以访问与 SAP Solman 中其他工作中心相关的所有关键数据。使用超链接，您可以访问分配给您的工作中心。

**我的家庭**工作中心包含以下功能 -

*   **概述**- 查看“我的家庭工作中心”下所有工作区域的概述。

*   **超链接**- 您可以直接在超链接下访问重要链接。

*   **刷新**- 刷新工作中心及其选项卡。

*   **任务**- 您可以在“任务”选项卡下访问分配的任务。

*   **报告**- 快速查看可用报告。