# SAP BW on HANA - 数据配置

* * *

数据配置涉及将数据复制到 HANA 数据库中，以便在 HANA 建模中使用并使用报告工具使用。SAP HANA 系统数据复制支持多种数据配置方法。

SAP HANA 复制允许将数据从源系统迁移到 SAP HANA 数据库。将数据从现有 SAP 系统移动到 HANA 的一种简单方法是使用各种数据复制技术。

可以通过命令行或使用 HANA studio 在控制台上设置系统复制。在此过程中，主要 ECC 或交易系统可以保持在线。HANA系统中有三种类型的数据复制方法 -

*   SAP Landscape Transformation (SLT) 复制方法
*   ETL 工具 SAP 业务对象数据服务 (BODS) 方法
*   直接提取器连接 (DXC) 方法