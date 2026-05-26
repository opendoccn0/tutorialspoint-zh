# SAP 测试 - TAO

---

SAP TAO（测试加速和优化）是用于执行 SAP 系统自动化测试的工具。SAP TAO 帮助客户加快为 SAP 系统创建自动化测试用例的过程。使用 TAO 的自动化测试是通过为 SAP 模块中的各种事务创建测试组件来执行的。

使用 TAO 的测试组件上传到 HP 质量中心。像这样创建的测试组件通常用于单个事务，并且可以在以后用于创建测试场景。该工具可以轻松地与 SAP Solution Manager 集成，以维护不同的测试组件。

简而言之，您可以说 SAP TAO 使 SAP 客户能够通过自动创建草稿测试用例和测试组件来自动化满足业务需求。

## TAO 的主要特点

SAP TAO 使客户能够将单个软件分解为多个部分，通过拖放每个部分，可以使用简单的界面将这些部分集成到测试用例中。

*   TAO 支持测试用例和数据的灵活重用。
*   如果系统有任何功能变化，由于这种变化，很容易维护测试用例。

SAP TAO 的常见版本是 TAO 2.0 和 TAO 3.0。

## SAP TAO 与其他工具集成

SAP TAO 的主要功能之一是它可以轻松地与各种工具集成以创建自动化测试用例。一些可以与 TAO 集成的常见工具是 -

*   SAP 解决方案经理 (Solman)。
*   惠普质量中心质量控制。
*   惠普质量测试专业版 `QTP`。

## SAP TAO 2.0

SAP TAO 2.0 是一个用于在系统回归测试期间创建自动测试用例的工具。它帮助 SAP 客户从事务屏幕创建不同的测试组件并将其参数化。

这些测试组件通常是为一个事务代码创建的，稍后可以将它们组合到测试场景中。它可以轻松地与 SAP Solution Manager 中的业务流程变更分析器集成。

SAP TAO 2.0 附带不同的服务包 `SP 02`、`SP 04` 和 `SP 06`。

SAP TAO 在 SAP 测试生命周期中执行以下任务 -

*   测试用例创建
*   受影响组件的再生
*   测试用例整合
*   测试执行

## SAP TAO 流程架构

下图显示了 SAP TAO 的流程架构。

![SAP TAO](img/0c38ff3a0c8d00601fdf8e25ec45a624.png)

步骤如下 -

*   第一步是获取 SAP 测试的要求。这包括了解 SAP 模块的功能并确定要执行的测试的要求。
*   接下来，从需求分析中获取信息来生成测试组件。
*   下一步是使用 SAP TAO 工具生成测试用例和组件。
*   最后一步是记录测试结果并用测试结果更新分析。

## 安装 SAP TAO 的先决条件

从此链接下载 SAP Solution Manager Solman 兼容性矩阵、Quality Center 和 SAP TAO - [http://service.sap.com](http://service.sap.com)

转至测试管理和其他信息 > 测试管理。它将显示 SAP TAO 支持的所有兼容组件。

检查系统环境中 SAP 系统组件的先决条件 -

*   SAP Solution Manager `SOLMAN` 的版本，在检查上述兼容性矩阵后。
*   所有测试系统上的 `ST-PI` 版本。
*   CRM 类型测试系统上的 `ST-A/PI` 版本。

对于 SAP Solution Manager 配置工作中心，确保需要进行测试的系统已连接到 `SOLMAN`。

SAP TAO 客户端安装需要在本地系统上进行以下配置 -

*   内存：4 GB。
*   可用磁盘空间：500 MB。
*   与 SAP Quality Center `QC` 服务器和 `SOLMAN` 的 LAN 连接。
*   管理权。
*   `SAPGUI` 具有最新的补丁级别。
*   Microsoft Excel 97 或更高版本。
*   用于 CRM UI 支持的 Microsoft Internet Explorer。