# SAP GRC - 访问控制启动板

* * *

在 SAP GRC 10.0 中，您可以使用访问控制启动板来维护 GRC 访问控制下的关键功能。它是一个可用于**风险分析和修复 (RAR)**的网页。

在 GRC 访问控制中，您可以使用风险分析和修复 (RAR) 功能来执行安全审核和职责分离 (SoD) 分析。它是一种工具，可用于识别、分析和解决与以下法规遵从性相关的风险和审计问题。在这里，您还可以协作定义以下内容 -

*   企业角色管理 (ERM)
*   合规用户配置 (CUP)
*   超级用户权限管理

![我的主页选项卡](img/4fa9f209653a8749c206f1d26ce6c3ab.png)

## 在 NWBC 创建新的 Launchpad

按照以下步骤在 NWBC 中创建一个新的 Launchpad -

**步骤 1** - 转到 PFCG 角色，然后打开角色 SAP_GRAC_NWBC

![显示角色](img/cbe8d76f4008328513bb3de7721be283.png)

**步骤 2** - 当您右键单击“我的主页”项时，您可以看到被调用的应用程序是**grfn_service_map?WDCONFIGURATIONID=GRAC_FPM_AC_LPD_HOME**，配置 ID 是**GRAC_FPM_AC_LPD_HOME**。

![标准应用](img/0641d1e23a4270a3ff93d3bb9b91015d.png)

**步骤 3** - 选择**应用程序配置**按钮，您可以看到应用程序配置屏幕 → 显示按钮。

![显示按钮](img/f0b7017ad0c6409f8f17b181feecded0.png)

**步骤 4** - 当您单击“显示”时，您可以看到此屏幕 -

![应用程序配置](img/dbef32defaba80dbb69920afa5983cbb.png)

**步骤 5** - 现在打开**组件配置**按钮。

![组件配置](img/aa6a1d1a7fcd9f66679c6c84ec11118d.png)

**步骤 6** - 单击此屏幕中的**配置 UIBB**按钮。您将被引导至以下屏幕 -

![配置组件](img/00fa3672aa1e9e46ed30cb56988e3ef7.png)

**步骤 7** - 您可以选择要映射到的启动板。如果您想创建新的 Launchpad，还可以将其映射到新角色。

![选择启动板](img/5eadbe0af12ac29d9d9e7937219ad379.png)

**步骤 8** - 要创建新的 Launchpad，请定义以下内容 -

*   使用您想要的菜单项创建一个新的启动板。

*   **创建应用程序GRFN_SERVICE_MAP**的新配置，或者您可以复制配置 ID **GRAC_FPM_AC_LPD_HOME**并进一步自定义它。

*   在新配置中，选择要关联的启动板。

*   创建一个新角色，并使用上一步中创建的自定义配置 ID将 webdynpro 应用程序**GRFN_SERVICE_MAP添加到其中。**

![添加 Web Dynpro](img/995f58b6920769a88ec3b005dfbb4eb7.png)