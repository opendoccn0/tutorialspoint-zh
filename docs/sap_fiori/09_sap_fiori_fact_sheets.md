# SAP Fiori - 情况说明书

* * *

情况说明书的重要特征如下。

*   情况说明书用于钻取业务运营中的关键信息和上下文信息。在 SAP Fiori 磁贴中，您可以深入了解更多详细信息。

*   它还允许您从一份情况说明书导航到所有相关的情况说明书。

*   情况说明书还允许您导航到**事务应用程序**以运行 SAP 事务。一些情况说明书还提供了地理地图的集成选项。

*   您可以从 Fiori Launchpad 搜索结果、其他情况说明书或事务或分析应用程序调用情况说明书。

*   情况说明书仅在 SAP HANA 数据库上运行，并且还需要 ABAP 堆栈，并且无法移植到 SAP HANA Live 第 2 层架构。

**示例**- 有一个情况说明书应用程序，其中心对象包含有关供应商合同的详细信息。您可以深入了解更多详细信息，例如供应商详细信息、合同条款、项目详细信息等。**企业搜索的配置**

## 激活用户界面服务

T 代码：**SICF**并激活下面给出的七项服务。

路径**/default_host/sap/bc/webdynpro/sap下**

*   ESH_eng_建模
*   Esh_eng_wizard
*   Esh_search_results_ui
*   Wdhc_帮助中心
*   路径/default_host/sap/es/下
*   座舱
*   树液链接
*   搜索

## 连接嵌入式搜索和 SAP HANA

使用**T 代码：SE38**

在程序字段中，输入**ESH_ADM_SET_TREX_DESTINATION**

![ABAP编辑器](img/662cf0a00b1b43b48e6242e7acd21fdf.png)

下一步是搜索之前创建的 RFC 连接并分配角色 - **SAP_ESH_LOCAL_ADMIN**

### 创建连接器

设置完上述角色后，下一步是运行**T 代码：ESH_COCKPIT**并单击**Create**。

选择要与嵌入式搜索一起使用的模型，然后单击创建连接器按钮。

![创建连接器](img/f82d07402da6c47277b36fe232de7300.png)

### 连接器索引

在 Admin Cockpit 中，选择要索引的连接器，然后单击“激活”。选择搜索和分析模型，然后单击开始，以便立即开始索引。单击“确定”。

![索引连接器](img/2f7070d79ac2bc5494dfb083939c6e1f.png)

### 在 SAP Business Suite 中激活搜索和情况说明书

SAP Fiori 搜索和情况说明书 - SAP 业务套件**BSESH_HANA_SEARCH**的 HANA 搜索。

启用情况说明书：SAP 业务套件的 HANA 导航**BSCBN_HANA_NAV**。