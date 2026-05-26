# SAP IDM - 架构

---

SAP 身份管理系统用于维护不同 ECC 应用程序之间的身份数据。您可以根据可用授权将数据从不同 SAP 应用程序导入到 IDM。从后端应用程序导入授权后，权限将添加到系统中，然后同步到后端应用程序。

用户界面用于在身份存储中执行不同的自我管理身份任务，并将更改复制回后端应用程序。

![SAP架构](img/79e7a04deecf422ef495af34a5d949e6.png)

## SAP 身份管理组件

大多数 SAP Identity 管理组件都在 `NetWeaver` 应用程序和 Java 服务器上运行。SAP IdM 的重要组成部分很少包括 -

*   SAP 身份存储

*   用户和管理员的用户界面

*   身份管理数据库

*   IdM 开发工作室

*   开发者工作室服务

*   运行时组件

身份存储提供来自多个来源的身份数据的一致视图，并有助于管理业务流程、日志记录和审计、密码管理以及访问管理的报告功能。身份中心从不同的应用程序存储库收集数据，转换为所需的格式并将其复制回源存储库。

## SAP IDM 架构的关键组件

IDM 的组件很少在 `SAP NetWeaver AS for Java` 上运行，其中包括用户和管理员的身份管理用户界面，但其他组件很少是单独安装的和独立的组件。下面提到的 SAP IDM 架构的关键组件 -

![SAP IDM 架构的关键组件](img/34acbce8b4ee655635f7466eaad5dee4.png)

管理员可以使用 `Software Provisioning Manager 1.0` 安装工具安装 SAP Identity Management。`Provisioning Manager 1.0v` 安装除 `IDM Developer Studio` 客户端、登录帮助和 `SAP IDM` 密码管理实用程序之外的所有 SAP Identity Management 组件。提到要使用外部客户端工具手动安装的组件。

### SAP IDM 调度程序实用程序

这用于在 IDM 系统中创建新的调度程序。通过使用用户界面组件 - 您还可以停止或启动调度程序。这可以通过用户界面组件或使用命令行选项来完成。

### IDM 运行时引擎

IDM 的该组件用于同步和配置任务，需要 `SAP Java 虚拟机` 来执行。