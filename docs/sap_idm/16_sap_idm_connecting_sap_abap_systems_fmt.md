# SAP IDM - 连接 SAP ABAP 系统

---

您可以配置 SAP Identity 管理系统以连接到 SAP ABAP 系统并配置 ABAP 用户。在 SAP IdM 8.0 或更高版本的配置框架中，您将连接器作为单独的包提供，名称为`com.sap.idm.connector.abap`。此连接器可用于将 SAP Identity 管理系统与 SAP ABAP 系统进行通信以进行用户配置。

![用于用户配置的 SAP ABAP 系统](img/75abcb122fc9504b1ccfa1c45364d479.png)

## 创建更新作业

在 IdM 开发人员工作室树视图中，您必须选择要为其创建作业的连接器包。例如：对于 ABAP 连接器包`com.sap.idm.connector.abap`。

接下来是转到作业文件夹，复制初始作业负载并将所需更新中的 ABAP 更新作业重命名为`ABAP-Update`。

![创建更新作业](img/dca929412ce23485e76e95d0e6f4bf91.png)

保持以下通道处于活动状态并禁用其他通道 -

*   阅读ABAP角色
*   读取ABAP配置文件
*   读取ABAP公司地址
*   读取Java角色
*   `WriteABAPRolePrivileges` - 仅当相应的读取通道处于活动状态时
*   `WriteABAPProfilePrivileges` - 仅当相应的读取通道处于活动状态时
*   `WriteABAPCompanyAddress` - 仅当 `ReadJavaRoles` 传递处于活动状态时
*   `WriteJavaRolePrivileges` - 仅当相应的 `ReadJavaRoles` 传递处于活动状态时

SAP IdM Developer Studio 中还有其他软件包可用于连接到其他 SAP 系统。您必须搜索 SAP Provisioning Framework 包，选择 IdM 文件并选择正确的文件。

例如，要连接到 SAP HANA 系统，您可以选择 HANA 连接器包文件`com.sap.idm.connector.hana.idmpck`。

![HANA 连接器包](img/05bee9fd07658728912eeff5e61802ce.png)

选择所需的包，该包将导入到 Identity Management Developer Studio 中。

![身份管理开发工作室](img/b9769e4f182cdd09307a4518d349cc20.png)