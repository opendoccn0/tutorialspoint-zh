# HANA 上的 SAP BW - 概述

由 SAP HANA 提供支持的 SAP Business Warehouse (BW) 通过数据仓库 (DW) 使用数据进行分析报告和数据分析，从而帮助您加快数据分析速度。您可以获得实时数据集成和数据建模等关键机会，从而获得数据库中大量数据的实时 BI 报告。

SAP Business Warehouse 继续充当强大的数据仓库工具，用于整合主数据并提供灵活的报告选项。通过将 BW 系统下的 SAP HANA 作为数据库，您可以将 DW 功能与快速内存数据库相结合，以实现性能改进和卓越的建模功能。

与 Oracle、SQL Server 等其他常见数据库相比，HANA 内存数据库要快得多，因此当由 HANA 作为其底层数据库提供支持时，DW 的执行速度要快得多。它结合了 BW 建模和 HANA 内存计算引擎这两种工具的强大功能来处理大量数据。

HANA 上的 BW 支持使用其他数据库无法实现的各种特殊数据库和报告功能 - 例如转换和 DSO 被移至 HANA 数据库，以提供更快的数据处理、数据加载性能、查询处理和优化、特殊的 HANA 建模功能等。

## 将 SAP BW 与其他数据库结合使用的缺点

以下是将 SAP BW 与其他数据库（例如 Oracle、SQL Server 和 IBM DB2）一起使用时的缺点。

*   **实时报告** - 将 BW 与其他数据库一起使用，您无法执行实时报告，因为数据仓库中没有实时数据。数据批量移动到业务仓库，因此无法用于实时报告。

*   **实施结构变更** - 要实施任何结构变更，这是非常耗时且艰巨的任务，因为与其他数据库供应商不兼容。要在 Business Warehouse 中实施任何结构更改，都需要 2-12 个月的时间。

*   **报告性能** - 您必须对每个应用程序执行报告性能优化和调整。

*   **兼容性** - 业务仓库中的数据是聚合和具体化的，您无法获取不同粒度级别的数据。HANA 支持执行报告时动态聚合。

![SAP BW 的缺点](img/d8a45f79dd303b125ee3e6bf7b7edc4b.png)

如前所述，与 Oracle 和 SQL Server 等其他数据库相比，HANA 速度要快得多。因此，当您将 HANA 功能与 BW 相结合时，您将获得卓越的数据处理和报告功能。

## BW on HANA - 主要客户

根据 SAP 的说法，世界各地各种规模和行业的组织都在利用 SAP HANA 平台的力量来转变其业务并创造新价值。它包括来自所有领域和地区的公司列表，这些公司已采用 HANA 作为数据库，并使用 HANA 数据库的内存功能和 BW 数据仓库功能。您可以使用以下链接查看在 HANA 上采用 SAP BW 的所有组织的列表。

[https://hana.sap.com/abouthana/customer-stories.html](http://go.sap.com/product/technology-platform/hana/customer-reviews.html)

![HANA 上的 BW](img/0ab06d4a004dce8a92103f701fbef27c.png)

### 宝洁

Procter & Gamble 已适应 SAP BW on HANA，并进行了以下业务转型。

*   利用 SAP 软件和服务提供可靠、实时的报告和更好的业务决策。

*   数据库大小从 36 TB 减少到 16 TB，减少了 55%。

*   数据加载速度提高 400%。

*   支持 35,000 名企业用户。

### 中心点能源公司

CenterPoint Energy 使用 SAP HANA 作为实现其战略愿景的基础。

*   创建营销目标只需 10 分钟，而时间则从 4 周缩短到了。

*   通过将数据加载到 SAP HANA 中取代手动数据复制，生产力提高了 200%。

*   预测分析引擎运行时间加快 98.8%（从 90 秒缩短到 1 秒）。

*   由 IVR 处理的呼叫比由座席处理的呼叫多 15%。

### 阿迪达斯

利用 SAP HANA 平台的阿迪达斯利用 SAP Fashion Management 应用程序领先于消费者需求。

*   从工厂到车间和电子商务渠道的完整可视性。

*   销售点数据分析可以更好地了解消费者。

*   夜间补货和分配运行速度显着加快。

## HANA 上的 BW：重要交易

以下是 BW on HANA 系统中使用的关键事务代码。

`RSA1` - 打开 BW 工作台

`RSMIGRHANADB` - 转换内存中优化的 BW

`SM59` - 为 SLT 配置 RFC 连接

`Ltr` - 配置可信 RFC

`RSPCM` - 监控周期性过程链

`RSPC` - 查看进程链运行的日志

`RSLIMO` - BW 精益建模器测试 UI