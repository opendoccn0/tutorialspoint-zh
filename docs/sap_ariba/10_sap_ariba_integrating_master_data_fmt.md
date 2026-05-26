# SAP Ariba - 集成主数据

在 SAP ERP 系统中，您可能拥有称为主数据的生成信息，需要将其与 Ariba Procurement 解决方案集成。在 Ariba Procurement 解决方案中，您可以配置从 SAP 导入标准数据的事件。主数据是特定业务或业务部门执行操作所需的数据。供应商是一种主数据，用于创建采购订单或合同。

## 常用 SAP 主数据列表

在本节中，我们将看到一些常用的 SAP 主数据：

### 客户大师

ERP 系统中的该字段用于存储 SAP ERP 系统中的客户相关信息。

### 供应商大师

供应商主数据用于在 SAP ERP 系统中存储供应商相关信息。

### 物料大师

物料主数据用于存储 SAP ERP 系统中的产品和组件相关信息。

### 物料清单

物料清单用于存储生产成品所需的组件列表。

### 路由

该字段用于存储生成成品所需的步骤或操作的列表。

### 状况记录

状况记录是存储在 SAP ERP 系统中的产品价格、税金、折扣或附加费。

### 采购信息记录

采购信息记录是供应商提供的零部件采购价格。

## 如何在 Ariba 中导入主数据？

要将主数据从 ERP 系统导入 Ariba，您可以使用以下任一方法：

*   通过使用`数据传输工具`。
*   您可以从`Ariba 管理员控制台`手动配置集成事件。
*   您还可以通过直接连接集成方法使用 `Ariba Integration Toolkit`。
*   使用 SAP 流程集成 `PI` 将主数据直接从 SAP ERP 系统集成到 Ariba 采购解决方案系统。

通常，Ariba 解决方案从 ERP 系统导入数据，这些数据需要从 SAP 创建采购订单、发票和收货信息。以下主数据导入到 Ariba Procurement 解决方案：

*   帐户分配类别
*   会计字段显示状态
*   WBS（工作分解结构）要素
*   货币兑换率
*   材料组
*   植物
*   采购组织
*   数据导入的特定于语言的名称
*   资产账户
*   成本中心
*   公司代码
*   总账科目
*   供应商地点
*   付款条件
*   汇款地点
*   用户和用户组
*   内部订单
*   采购团体
*   供应商
*   税码

## 导入主数据的附加条件

要执行主数据导入，必须下载运输请求并将其导出到 SAP ERP 系统。在开始导入主数据之前，必须实施以下 SAP 注释：

```
1716777
```

注意 - `1716777` 是与显示类时运行时错误 `IMPORT_WRONG_END_POS` 相关的 SAP 注释。

必须创建授权对象以允许运行导入事务。授权对象是传输系统的一部分，它们应该具有在 `PFCG` T 代码下定义的角色。在 `PFCG` 角色下，您应该分配 `Ariba RFC` 功能模块。例如，`/ARBA/BAPI_PO_CREATE1` 和其他 Ariba Procure-to-Pay 功能模块。

应使用以下详细信息创建执行数据导入的授权对象：

*   对象名称：`F_KKMIGRAT`
*   描述：`FI-CA IS` 迁移工作台
*   授权类别：`FI` 授权

字段：

*   肌电图激活 = `1`
*   `EMG_FIRMA` = `*`
*   `EMG_GROUP` = `FIL`创建

要维护授权对象，请转到 T 代码：`SU21` 并创建一个新的授权对象。

![维护授权对象](img/0e33e050246ad874fefe4ceffdf6ff5c.png)

## 在 Ariba 中导入主数据时的限制

在执行从 SAP ERP 到 Ariba 采购解决方案的主数据导入时，您会遇到一些限制：

*   如果您的供应商位置链接到多个供应商，则不支持将其集成到 Ariba Procurement 解决方案。
*   使用直接集成工具包导出的主数据无法存档。
*   在 SAP 系统中，您可以创建有天数限制的付款条件；但是，Ariba Procurement 解决方案付款条款不支持天数限制。
*   增量加载只能针对特定的主数据任务运行。

## SAP ERP 和 Ariba 中的字段映射

要执行主数据导入，您需要创建 SAP 和 Ariba Procurement 字段值的映射。要执行数据导出，必须维护自定义表 `/ARBA/FIELD_MAP` 以映射 SAP 和 Ariba Procurement Solution 系统字段值。

应保持以下值：

![映射字段](img/fb596f3d2d54ed114d1e281726f98c22.png)

如果您不执行字段映射，与 SAP 集成的 Ariba 采购解决方案将在 Ariba 采购解决方案中显示 SAP 字段名称。下面给出的示例显示了如何映射字段：

![SAP 字段](img/fed0cbcd21e5f8180b83155a146cbe4e.png)

## 在 SAP 系统中创建授权对象

要为授权对象创建角色，请使用 T 代码：`PFCG` 并输入角色名称。

![角色维护](img/b2ed53799030553b05d3496eb98499f9.png)

单击“单一角色”选项；它将打开“授权”选项卡 → “更改授权数据”。

![单一角色选项](img/04774ecbb7393084c8f7b2c1b5f368e1.png)

在模板页面中，不要选择模板。在“手动选择授权”页面的“授权对象”文本框中输入名称。确保输入 `/ARB` 并单击 **继续**。

**更改角色** - 出现授权页面，需要输入父节点；例如，`ZTRANSACTION_DATA` 来扩展它。您可以看到您创建的 `/ARB` 对象类。

![改变角色](img/0acfd0d9e6a1be225076b18634dde676.png)

现在，单击“程序名称”子节点。将出现“字段值”对话框。在“字段值”对话框中，确保您具有以下条目：

```
Object: /ARBA/PROG
Field name: PROGRAM
```

在“值内部”部分的“从”列中输入所有交易数据报告名称。保存条目并重新生成创建的配置文件。

## 导入供应商数据

为了导入供应商数据，Ariba Procurement Solution 与 SAP 集成，使用下表中的字段将供应商数据下载到 `SupplierConsolidated.csv`：

*   `LFA1`（供应商主表）中可用的供应商
*   对于给定 `PORG` 未标记为删除的供应商
*   没有集中采购区块的供应商
*   未因任何职能而被阻止的供应商

您需要确保表中的 `SystemID` 和供应商字段的值保持正确。导入供应商数据时，`SystemID` 字段的值将导入到 `.csv` 文件中。

功能模块 `/ARBA/VENDOR_EXPORTCSV`
文件：`SupplierConsolidated.csv`、`PurchaseOrgSupplierCombo.csv`

## 导入供应商位置数据

在维护供应商位置数据时，使用这两个参数：`/ARBA/SL_VENDOR_ADDRESS` 和 `/ARBA/SL_PARTNER_TYPE`。导入供应商位置数据时，您必须在 `/ARBA/TVARV` 表中至少维护这些参数之一。如果您不维护这些参数之一，则会显示错误。

功能模块 `/ARBA/SUPPLIER_LOCATION_EXPORTCSV`
文件：`SupplierLocationConsolidated.csv`

## 导入付款条件数据

付款条件表示采购组织与供应商在付款到期前指定天数内协商的折扣。

功能模块 `/ARBA/PAYMENTTERM_EXPORTCSV`
文件：`PaymentTermsConsolidated.csv`