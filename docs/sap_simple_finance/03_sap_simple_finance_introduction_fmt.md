# SAP 简单财务 - 简介

---

SAP Simple Finance 提供由 SAP HANA 提供支持的会计解决方案。S/4 HANA Finance 具有不同的财务和会计管理流程，高效支持运营。使用 SAP S/4 HANA Finance，您有以下版本：
- SAP S/4HANA 财务 1605
- SAP S/4HANA Finance，内部部署版 1503
- SAP Simple Finance Add-On for SAP Business Suite 由 SAP HANA 提供支持

**注意** - SAP Simple Finance 也称为 SAP S/4 HANA Finance。随着 1605 版本的发布，SAP Simple Finance 仅称为 S/4 HANA Finance，这将是 SAP Simple Finance 其他版本的唯一名称。

在安装 SAP S/4 HANA Finance 期间，会安装各种前端和后端组件。

![安装](img/33e917dd5451b290b6edee7844aacd30.png)

## SAP Simple Finance ─ 主要功能

SAP Simple Finance 可使用以下功能：

### 财务规划与分析

使用 SAP Simple Finance，组织可以将其作为持续流程进行预测、计划和预算。通过使用预测分析，您可以预测业务决策对组织财务报告的影响。

### 会计和金融

通过使用先进的财务和会计功能，组织可以满足法律条款并按时完成财务报告。

### 金融风险管理

使用预测分析，组织可以在早期阶段发现财务流程中的风险，并找到缓解风险的方法。根据市场标准很容易找到最佳的投资利率。

### 风险与合规管理

使用强大的财务流程，可以轻松防止对组织中敏感数据的未经授权的访问。欺诈和滥用行为很容易被发现，组织可以主动平衡所有财务流程的风险。

## 技术系统格局

SAP S/4 HANA Finance 是基于 SAP NetWeaver 和 SAP ERP Business 套件开发的。以下是 S/4 HANA Finance 后端的最小系统架构（不含 SAP Fiori 和智能业务应用程序）。

SAP S/4 HANA Finance 涉及 ERP 6.0，将更新至 SAP ERP 6.0 的 SAP ep8，并且与物料管理、销售和分销等其他 ERP 应用程序紧密集成。

![技术系统格局](img/02f1410db8d5ab9eedb0353482943e47.png)

SAP S/4 HANA 附带简化的数据模型。表和索引将被删除并替换为基础数据库中的 HANA 视图。

SAP S/4 HANA Finance 使用 HANA 的内存计算能力。要运行 SAP S/4 HANA，您必须使用 NetWeaver 7.5 附带的 ABAP 技术的最新功能。

### 中央财政

`Central Finance` 用于过渡到 SAP S/4 HANA Finance，而不影响当前的系统环境。使用 `Central Finance`，您可以通过将本地系统中的通用实体映射到中央系统中的一组通用主数据来实现通用报告结构。

对于从源系统到 `Central Finance` 的数据复制，您必须使用 `SAP Landscape Transformation Replication Server`。

您可以使用软件更新管理器 (`SUM`) 执行 SAP S/4 HANA Finance 的安装并执行系统升级以及增强包安装。

**注意** - 无法使用经典数据库安装 SAP S/4 HANA Finance，并且您必须确保在安装之前迁移到 SAP HANA。S/4 HANA Finance 安装完成后，您将无法迁移到 SAP HANA。