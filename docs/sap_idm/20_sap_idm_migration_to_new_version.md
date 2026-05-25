# SAP IDM - 迁移到新版本

* * *

您还可以将 SAP Identity Management 7.1/7.2 升级到版本 8.0。如果您运行的是 SAP IdM v7.1，然后要升级到版本 8.0，则需要首先升级到 SAP IdM v7.2。要迁移到 SAP Identity Management 8.0，您当前的系统应在 v7.2 SP09 或 v7.2 SP10 上运行。

SAP Identity Management v8.0 较旧版本有一些关键改进 -

*   使用 IDM Developer Studio 作为 Eclipse 插件的选项

*   易于与其他 SAP 系统集成

*   更好的安全性和访问控制

在开始升级之前应执行以下检查 -

*   所有调度员都应该停止。

*   应停止 REST API 和用户界面。

*   应备份数据库和身份数据。

*   要升级 SAP IdM 数据库，您应该使用 mxmc_update 脚本。

您可以单独执行 SAP Idm 8.0 版本的安装并在安装后，您需要将 key.ini 文件从 7.2 系统复制到上述路径 -

*   在数据库节点上使用此位置 - /usr/sap/<SID>/SYS/global/security/data/Key/Keys.ini

*   在运行时环境中使用此位置 - /usr/sap/<SAPSID>/IDM<Instance_Number>/Identity_Center/Key/Keys.ini

*   您应该将 Keys.ini 文件设置为引用此路径 - \\<host>\sapmnt\<SAPSID>\SYS\global\security\data\Key\Keys.ini，其中 <SAPSID> 是 SAP Identity 的 SAP 系统 ID管理系统

*   接下来是从 SAP IdM v7.2 执行身份存储导入

*   接下来是从 SAP IdM v7.2 执行存储库导入

*   接下来是从 SAP IdM v7.2 执行导入作业文件夹

*   接下来是从 SAP IdM v7.2 执行导入数据