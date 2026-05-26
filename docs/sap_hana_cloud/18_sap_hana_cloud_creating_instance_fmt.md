# SAP HANA Cloud - 创建实例

要在 Cloud Foundry 中创建 SAP HANA Cloud 实例，您必须确保在全局账户中创建子账户并且子账户中存在空间。Cloud Foundry 支持也在子账户内启用。

## 企业实例中存在以下服务计划

*   `HANA` - 创建 SAP HANA 数据库实例
*   `Relational-data-lake` - 创建 SAP HANA Cloud、数据湖实例
*   `HANA-cloud-connection` - 在HANA DB和数据湖实例之间创建连接
*   `Adaptive-server-enterprise` - 创建 SAP HANA Cloud 自适应服务器企业实例
*   `Adaptive-server-enterprise-replication` - 创建 SAP HANA Cloud 自适应服务器企业复制实例

## 创建 HANA 数据库实例

要创建 HANA 数据库实例，请导航到 `SAP BTP 主控室` → `Cloud Foundry 空间` → `SAP HANA Cloud`。

![SAP HANA](img/8c653d891c35ae266a695dede0735088.png)

这将带您进入 SAP HANA Cloud Central 页面，转至 `创建` → 从下拉列表中选择 `SAP HANA 数据库` 以创建实例。您可以选择要在其中创建此实例的组织和空间。

![云中心](img/8011a1d403617644a3ef110ff7d386fb.png)

## 指定实例详细信息

在下一个窗口中，您需要提供实例详细信息，如下所示：

*   `组织`- 这显示了创建此数据库实例的 Cloud Foundry 组织。
*   `空间`- 这显示 Cloud Foundry 中创建此数据库实例的空间名称
*   `实例名称`- 提供实例的名称。请注意，实例名称应以字母数字字符开头和结尾，并且可以包含下划线字符 `_`。
*   `描述` - 提供数据库实例的简要描述。
*   `管理员密码`- 您需要提供数据库超级用户“DBADMIN”的密码。
*   `根据密码政策`- 密码必须至少包含 8 个字符，并且至少包含 1 个大写字母、2 个小写字母和至少 1 个数字。密码不得包含用户名、字符 `' " ` \ ; [ ]` 或控制字符，例如换行符、退格键、制表符。

![位置基础知识](img/6333668de20bda8df6430d53264ab4cb.png)

![数据库管理员](img/1894f6de70488292609cdc2ef8bc6fc5.png)

## 指定 SAP HANA DB 的参数

接下来是指定 SAP HANA DB 的参数：

*   `内存`- 提供 HANA 数据库实例的内存大小。

**注意：**如果您使用 Microsoft Azure，则可以选择 32 GB 至 3776 GB 内存，而 AWS 则可以选择 30 GB 至 3600 GB 内存。

*   `计算`- 提供 SAP HANA 数据库的 vCPU 数量。这通常是根据分配的内存大小来分配的。
*   `存储`- 这是 SAP HANA 数据库的可用存储空间。这是根据 HANA 数据库的内存大小分配的。

**笔记：**

Microsoft Azure，存储值范围为 120 GB 到 9480 GB。

Amazon Web Services，存储值范围为 120 GB 到 9660 GB。

如果需要，请提供 HANA 数据库和数据湖的高级参数，然后单击“创建实例”。这将在您的 HANA 云平台中创建 HANA 数据库实例。