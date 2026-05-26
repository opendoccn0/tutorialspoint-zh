# SAP SuccessFactors - 集成附加组件

SAP ERP HCM 和 SuccessFactors HCM 的集成插件允许您集成两个环境之间与组织结构、组织数据、薪酬和资格数据相关的数据。

## 补偿数据

您可以通过将数据从薪酬 SAP ERP HCM 传输到 SuccessFactors BizX 来支持业务执行的薪酬流程。还可以将计划薪酬数据从 SuccessFactors Business Execution 传输到 SAP ERP HCM，并且您可以在 HCM 套件的工资单周期中导入此数据。

## 员工资料

集成附加组件允许您将员工和组织数据从 SAP ERP HCM 传输到 SuccessFactors，并且您可以在 SuccessFactors 业务执行 (BizX) 上管理人才管理流程。

## 评估数据

您可以通过将数据从 SAP ERP HCM 传输到 SuccessFactors 云来管理劳动力规划和分析。

## 集成附加版本

集成附加版本如下：

*   `SAP ERP HCM` 和 `SuccessFactors BizX` 的集成附加组件 1.0
*   `SAP ERP HCM` 和 `SuccessFactors BizX` 的集成附加组件 2.0
*   `SAP ERP HCM` 和 `SuccessFactors` 的集成附加组件 3.0

在下图中，您可以看到 `SAP ERP HCM` 套件和 `SAP SuccessFactors HCM` 之间的集成。

![SAP流程集成](img/1dbb99e96b2e8f24eb8c49bfe79501b3.png)

您可以看到员工预聘数据已从 HCM 套件导出到 SuccessFactors 入职。当在 SuccessFactors 中完成入职任务时，会提取数据并将信息从 SuccessFactors 入职发送到 SAP ERP HCM 套件。导出和导入的数据分阶段存储，并使用事务：`HRSFI_ONB_HIRE`，您可以将数据移动到员工主数据。

## 中间件和景观

作为集成场景的一部分，可能有两种类型的景观：

*   `SAP PI` 是 `SAP ERP HCM` 本地环境的一部分。
*   `SAP HCI` 是 `SAP ERP HCM` 套件中的一个独立组件。

集成插件支持使用中间件的集成场景。您可以使用 `SAP Process Integration (PI)` 或 `SAP HANA Cloud Integration (HCI)` 将内容作为中间件传输。当您使用 `SAP Process Integration` 作为中间件时，会嵌入集成插件，并且集成连接插件是本地 SAP ERP HCM 套件的一部分。

当您使用 `SAP HANA Cloud Integration` 作为中间件时，它被视为与 `SAP ERP HCM` 套件不同环境的一部分。