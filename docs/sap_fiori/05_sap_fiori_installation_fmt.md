# SAP Fiori - 安装

SAP Fiori 安装涉及前端、后端组件的安装，如果是分析应用程序，还涉及 HANA 组件的安装。这些组件作为单独的产品提供，因此必须单独安装。

通过 SAP Fiori 应用程序库和维护规划器的集成，安装过程得到了简化。它允许您从 SAP Fiori 应用程序库的可用应用程序列表中进行选择，以及它们的安装和配置先决条件。

下图显示了总结的分步过程。

*   **步骤1**显示如何根据不同的SAP Fiori应用程序检查安装的先决条件。
*   **步骤2**到**步骤5**根据不同的Fiori Apps确定要安装的前端和后端组件。
*   **步骤6**到**步骤10**确定设置 SAP Fiori 环境要执行的配置步骤。

![安装](img/603f595b2376cb0f712b056d70859c94.png)

让我们详细了解一下该过程。

## 第 1 步：SAP Fiori – 先决条件

检查先决条件包括检查以下内容 -

*   `NetWeaver` 网关服务器 `NW 7.31 SPS04` 或更高版本或 `NW 7.4 SPS04` 或更高版本
*   `NW` Central UI 插件 `NW 7.31 SPS04` 或更高版本或 `NW 7.4 SPS04` 或更高版本
*   商务套件 UI 插件
*   后端商务套件服务器 `NW 7.4 SPS04` 或更高版本
*   数据库 `HANA 1.0`

![先决条件](img/43a4d3bb632ea246b548dbd0cdd812f0.png)

在 SAP 前端服务器上，必须安装一些组件才能安装 SAP `NetWeaver` 网关。如果您在前端服务器上安装 `NW 7.31 SPS04`，则必须单独安装以下组件。

如果您在前端服务器上安装 `NW 7.4 SPS04`，则会自动安装这些组件。

![SAP NW网关](img/a01626a7a220b0c5e7e7d4a47fb6c644.png)

您可以使用 Software Update Manager 和 Maintenance Optimizer 进行安装。

## 第 2 步：下载 SAP Fiori

下载软件 - [SAP SWDC](https://websmp101.sap-ag.de/)

请按照下图所示的步骤进行操作。

单击“安装和升级”，如下图所示。

![下载 SAP Fiori](img/308c709e68feadceb4718cb608f903aa.png)

单击链接 `AZ` 索引。

![单击 AZ 链接](img/4bc29b06a29cff64cae58edf1c457e5f.png)

打开带有 `A – Z` 索引的页面后，单击 `N → NetWeaver Gateway → SAP NetWeaver Gateway 2.0`。

![安装和升级N](img/64f4ce69ab55a67f720b6261198fb7e9.png)

![NetWeaver网关](img/063bb7573f412b38a90387038b2ed958.png)

![升级N](img/c12bfd7856c91d2ac620d340d7f204ab.png)

## 步骤 3：安装 SAP Fiori

下一步是安装 `Central UI-Add On` 和 `SAP Fiori Launchpad`。根据您的 `NetWeaver` 版本安装 Central UI Add-On。

| NetWeaver网关版本 | 中央用户界面插件 | 组件名称 |
| --- | --- | --- |
| `EHP3 FOR SAP NETWEAVER 7.0 (AS ABAP)`（最低 `SPS 04`） | `UI ADD-ON 1.0 FOR NW 7.03`（最低 `SPS 06`） | `SAP UI 附加基础架构 V1.0`<br>`SAP UI2 服务 V1.0`<br>`SAP UI5 客户端 RT 作为 ABAP 1.00`<br>`SAP IW BEP 200`<br>`SAP UI2基础版V1.0`<br>`SAP UI2 IMPL。适用于西北7.31 V1.0` |
| `SAP NETWEAVER 7.4 (AS ABAP)`、`SAP NETWEAVER 7.4 FOR SUITE (AS ABAP)`（两者至少需要 `SPS 04` 和组件 `SAP UI 7.40 SP05`） | `SAP NetWeaver 7.4` 安装中包含所有必需的组件。确保上述所需组件均已就位。 | |

下一步是根据您的商务套件安装特定于产品的 UI 插件 -

*   ERP：`SAP ERP 6.0` 的 `EHP7 UI`
*   SRM：`SAP SRM 7.0` 的 `EHP3 UI`
*   SCM：`SAP SNC` 可用性 `1.0`
*   CRM：`SAP CRM 7.0` 的 `EHP3 UI`
*   PORTF 和项目管理：`SAP PORTF PROJ MGMT 6.0` 的 UI
*   GRC：`SAP ACCESS CONROL 10.1 SP3` 的 UI

所有这些附加组件都是不可修改的。这意味着，不需要对后端进行任何更改，也不需要停机来安装这些附加组件。

`OData` 部分由产品（即 `SAP ERP 6.0` 的 `EHP7`）通过后端增强包提供。您不需要单独安装 `SAP Fiori Add-On` 组件。

## 检查 SAP Fiori 中已安装的组件

检查 SAP Fiori 中已安装的组件 -

登录 `SAP Logon` → 转到后端服务器 → 系统 → 状态 → 组件版本。

![转到状态](img/8d0cf668f0256297f3a5b8205843fa47.png)

![组件版本](img/d3471827aac240831fd9da709440ebaf.png)

![成分](img/76690830c4496f12f3046a92fcb2a051.png)

上述 `SRA` 组件适用于特定应用程序。这些是后端系统中可用的 `OData` 服务。