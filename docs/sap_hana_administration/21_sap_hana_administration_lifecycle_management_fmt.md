# SAP HANA 管理员 - 生命周期管理

* * *

SAP HANA 生命周期管理包括 HANA 系统中的两个功能：用于执行更新和自定义 SAP HANA 平台的平台生命周期管理，以及用于管理基于 SAP HANA 系统和传输的应用程序的应用程序生命周期管理。

![应用程序生命周期管理](img/fb96319aabe5a736cec36c930178bd8e.png)

## SAP HANA Admin ─ 平台生命周期管理

`SAP HANA Platform Lifecycle Manager` 可用于执行 `SAP HANA` 系统的安装和更新、配置其他组件、安装后配置、添加或删除主机、查看系统信息以及配置服务间通信。

以下是 `SAP HANA Platform Lifecycle Manager` 的主要功能 -

*   您可以通过在系统架构目录 `SLD` 下注册，将 `SAP HANA` 系统与 `SAP Solution Manager` 等业务解决方案集成。

*   您还可以向 `SAP HANA` 环境添加/删除主机。

*   您可以添加和配置其他组件、重命名 `HANA` 系统，也可以将单个容器系统转换为多个容器系统，反之亦然，如以下屏幕截图所示。

![SAP HANA 管理员](img/547bf41cdb7ff13dee919535a567afa5.png)

在上面的屏幕截图中，您可以在 `SAP HANA Platform Lifecycle Management` 下看到不同的选项。

`SAP HANA` 平台生命周期管理可以通过三种方式访问​​ -

*   网页用户界面
*   图形用户界面
*   命令行

## SAP HANA Admin ─ 应用程序生命周期管理

您可以使用 `SAP HANA` 应用程序生命周期管理来支持 `SAP HANA` 应用程序开发生命周期的所有阶段，定义应用程序结构以执行应用程序的传输和更新管理。

`SAP HANA` 应用程序生命周期管理器支持应用程序开发的各个阶段 -

*   **模型**- 定义包结构，定义包层次结构，并将包分配给交付单元以进行应用程序开发。

*   **开发**- 在包中执行应用程序开发并跟踪更改。

*   **运输**- 运输您开发的应用程序，可以使用运输产品或交付单元来完成。

*   **组装**- 组装您开发的产品和翻译交付单元以组装您的附加产品。

*   **安装**- 从 `SAP` 支持门户安装产品和软件组件。

### 访问 `SAP HANA` 应用程序生命周期管理 (`ALM`)

要访问 `SAP HANA ALM`，您可以打开 `SAP HANA Cockpit` 并导航到 `SAP HANA` 应用程序生命周期管理。

![使用权](img/bcde7847b5bb37565ba171f8faa05906.png)

您可以从此处单击“HANA 应用程序生命周期管理”，也可以直接使用 `Web` 浏览器打开。

`http://<WebServerHost>:80<SAPHANA 实例>/sap/hana/xs/lm`

**示例**- 在我们的系统中，使用链接访问 `HANA ALM` - `https://hanaerp:4312/sap/hana/xs/lm/?page=HomeTab`

![已访问](img/18fe7002b67aa336870c9cba3736e95f.png)

在 `SAP HANA Cockpit` 中，您可以使用 `SAP HANA` 应用程序生命周期管理以及 `SAP HANA` 应用程序安装和更新组中提供的磁贴。这些瓷砖可以根据您的要求进行定制。

![定制](img/b642f93b36f980e57ce6ed97566d5909.png)

### `SAP HANA` 应用程序生命周期管理角色

为了执行 `SAP HANA` 应用程序生命周期管理任务，您应该向用户分配应用程序生命周期管理角色。`SAP HANA` 系统中有多种角色可用于执行 `HALM` 任务。很少有关键角色包括 -

`sap.hana.xs.lm.roles::管理员`

需要此角色才能在 `SAP HANA` 应用程序生命周期管理中执行所有读取和写入操作，并向 `SAP HALM` 环境中的其他用户授予访问权限。

`sap.hana.xs.lm.roles::开发人员`

该角色需要执行更改、处理更改列表以及从开发角度将对象添加到更改列表。

`sap.hana.xs.lm.roles::执行传输`

此角色需要执行特定的运输操作，但他们无法执行系统注册或维护系统、定义新的运输路线、交付单元或存储库中的新包。

可以使用 `SAP HANA Cockpit` 或在 `SAP HANA Studio` → 安全选项卡下将这些角色分配给用户。

![安全选项卡](img/81951e571b4db0dadf966f28ee68789d.png)

在上面的屏幕截图中，您可以看到可以分配给用户以执行开发和传输任务的不同 `SAP HANA` 应用程序生命周期管理角色。