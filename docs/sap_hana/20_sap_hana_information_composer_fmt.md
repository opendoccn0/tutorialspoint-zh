# SAP HANA - 信息编辑器

---

SAP HANA Information Composer 是一个自助建模环境，供最终用户分析数据集。它允许您将数据从工作簿格式（`.xls`、`.csv`）导入到 HANA 数据库中并创建建模视图以进行分析。

Information Composer 与 HANA Modeler 有很大不同，两者都是针对不同的用户组而设计的。在数据建模方面拥有丰富经验的技术过硬的人员会使用 HANA Modeler。没有任何技术知识的业务用户使用 Information Composer。它提供简单的功能和易于使用的界面。

## 信息编辑器的特点

*   **数据提取** - Information Composer 有助于提取数据、清理数据、预览数据以及自动化在 HANA 数据库中创建物理表的过程。

*   **操作数据** - 它帮助我们组合两个对象（物理表、分析视图、属性视图和计算视图）并创建可供 SAP Business Objects Analysis、SAP Business Objects Explorer 等 SAP BO 工具和 MS 等其他工具使用的信息视图。

*   它以 URL 的形式提供集中式 IT 服务，可以从任何地方访问。

### 如何使用 Information Composer 上传数据？

它允许我们上传大量数据（最多 500 万个单元格）。访问信息编辑器的链接 - `http://<服务器>:<端口>/IC`

登录 SAP HANA 信息编辑器。您可以使用此工具执行数据加载或操作。

要上传数据，可以通过两种方式完成：

*   将 `.xls`、`.csv` 文件直接上传到 HANA 数据库。
*   另一种方法是将数据复制到剪贴板，然后从那里复制到 HANA 数据库。

它允许数据与标头一起加载。

在信息编辑器的左侧，您有三个选项：

选择数据源 → 数据分类 → 发布

![上传数据](img/32c84f643c0153d4217f2c2680e0ac03.png)

一旦数据发布到 HANA 数据库，您就无法重命名表。在这种情况下，您必须从 HANA 数据库的 Schema 中删除该表。

"SAP_IC" 模式，其中存在 `IC_MODELS`、`IC_SPREADSHEETS` 等表。您可以在这些表下找到使用 IC 创建的表的详细信息。

![电子表格](img/468789af38bcf9043aa94577cebcb0f3.png)

## 使用剪贴板

在 IC 中上传数据的另一种方法是使用剪贴板。将数据复制到剪贴板并在 Information Composer 的帮助下上传。Information Composer 还允许您查看数据预览，甚至提供临时存储中的数据摘要。它具有内置的数据清理功能，用于消除数据中的任何不一致之处。

清理数据后，您需要对数据进行分类（无论其是否归属）。IC 具有内置功能来检查上传数据的数据类型。

最后一步是将数据发布到 HANA 数据库中的物理表。提供表的技术名称和描述，这将加载到 `IC_Tables` 架构中。

### 使用通过 Information Composer 发布的数据的用户角色

可以定义两组用户来使用 IC 发布的数据。

*   `IC_MODELER` 用于创建物理表、上传数据和创建信息视图。

*   `IC_PUBLIC` 允许用户查看其他用户创建的信息视图。此角色不允许用户使用 IC 上传或创建任何信息视图。

### Information Composer 的系统要求

**服务器要求：**

*   至少需要 2GB 可用 RAM。
*   服务器上必须安装 Java 6（64 位）。
*   Information Composer 服务器在物理上必须位于 HANA 服务器旁边。

**客户要求：**

*   安装了 Silverlight 4 的 Internet Explorer。