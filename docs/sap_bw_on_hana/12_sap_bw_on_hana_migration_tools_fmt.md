# HANA 上的 SAP BW - 迁移工具

要执行 SAP BW 系统到 HANA 的迁移，您可以使用以下迁移工具。

## 软件供应经理

软件配置管理器允许您执行各种配置任务，并涵盖具有不同产品的广泛平台。Software Provisioning Manager 可用于设置独立引擎、用于系统迁移或复制 NetWeaver 系统。

软件配置管理器 `1.0` 支持基于 SAP NetWeaver 的 SAP 系统的以下配置方案：

*   安装新系统、实例和独立引擎
*   现有系统的系统副本
*   系统改造，例如通过系统重命名和双栈拆分
*   删除系统、实例和独立引擎

`Software Provisioning Manager 1.0` 支持以下 SAP NetWeaver 版本、SAP Business Suite 产品以及基于它们的 SAP Solution Manager 版本。

您可以从以下 URL 获取最新版本：`https://help.sap.com/sltoolset`

**1680045 - 软件配置管理器 `1.0` SP17 发行说明**

## SAP HANA 的 SAP BW 迁移驾驶舱

此工具用于轻松访问最常用和有用的工具，用于将 SAP BW 系统迁移到 SAP HANA 并针对 SAP HANA 进行优化。

SAP HANA 的 SAP BW 迁移驾驶舱结合了多种工具，使现有 SAP BW 部署顺利且轻松地迁移到 SAP HANA 平台。

要使用驾驶舱，请安装并运行 ABAP 程序。为了使用检查更新功能，您可能必须维护代码第 `21` 行和第 `22` 行中的代理设置。

**程序：`ZBW_HANA_MIGRATION_COCKPIT`**

该工具可与 SAP BW 版本 `3.5` 或更高版本一起使用。

要获取该工具，您可以参考 SAP Notes `1909597` - SAP BW Migration Cockpit for SAP HANA。

转到附件选项卡，您可以下载 zip 文件。

![SAP BW 迁移驾驶舱](img/e76ac7ab92c586d5ca372e4fd2817401.png)

如果任何工具在您的本地系统上不可用，您可以参考文档选项卡，并且可以访问在线帮助和可用的 SAP Notes。

本 SAP 说明由以下内容组成：

| 数字 | 标题 |
| :--- | :--- |
| `1729988` | 由 SAP HANA 提供支持的 SAP BW - 检查表工具 |
| `1736976` | HANA 上的 BW 规模报告 |
| `1908367` | SAP BW 转换查找器 |
| `1847431` | SAP BW ABAP 例程分析器 |

## SUM 的数据迁移选项

软件更新管理器 (`SUM`) 下的数据迁移选项 (`DMO`) 在一个工具中简化了 Unicode 转换、系统更新和数据库迁移。

**SAP 说明 `2257362` - SUM `1.0` SP17 的数据库迁移选项 (`DMO`)**

要使用 `DMO` 执行数据库迁移，需要 SAP HANA 版本 `8.5` 或更高版本。目标数据库 SAP HANA 依赖于不同需求的源数据库来执行升级。

| 源数据库 | 要求/限制 |
| :--- | :--- |
| `Oracle` | Oracle 版本 `11.2` 或更高版本 |
| `MaxDB` | MaxDB `7.7`：版本 `7.7.07.47` 或更高版本<br>MaxDB `7.8`：版本 `7.8.02.028` 或更高版本<br>MaxDB `7.9` 或更高版本：无限制<br>不支持目标版本 `SAP_BASIS 740 SP11` |
| `MS SQL` | MS SQL `2005`（可根据要求提供）或更高版本。源 SAP 版本必须基于 `SAP_BASIS 700` 或更高版本 |
| `DB2`（用于 z/OS 的 `DB2`） | `SAP_BASIS` 的目标版本是 `740 SP12` 或更高版本 |
| `DB4`（i 版 `DB2`） | 源 SAP 版本必须基于 `SAP_BASIS 700` 或更高版本<br>DB4 i `7.1` 或更高版本<br>目标 SAP 版本必须基于 `SAP_BASIS 740 SP10` 或更高版本 |
| `DB6`（用于 Linux、UNIX 和 Windows 的 `DB2`） | DB6 版本 `09.01.0000` 或更高版本（如果目标 `SAP_BASIS` 版本低于 `740 SP8`）<br>DB6 版本 `09.7 FP5` 或更高版本（如果目标 `SAP_BASIS` 版本为 `740 SP8` 或更高版本） |
| `SAP HANA` | 不支持 SAP HANA 作为源数据库 |
| `SAP ASE` | SAP ASE 版本 `16.0 SP02` 修补程序级别 `02` 或更高（如果 `SAP_BASIS` 的目标版本为 `750` 或更高）<br>根据 PAM，如果 `SAP_BASIS` 的目标版本低于 `750` |