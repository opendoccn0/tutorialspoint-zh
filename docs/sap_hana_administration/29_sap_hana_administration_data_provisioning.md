# SAP HANA 管理员 - 数据配置

* * *

SAP HANA 复制允许将数据从源系统迁移到 SAP HANA 数据库。将数据从现有 SAP 系统移动到 HANA 的一种简单方法是使用各种数据复制技术。

可以通过命令行或使用 HANA studio 在控制台上设置系统复制。在此过程中，主要 ECC 或交易系统可以保持在线。HANA系统中有三种类型的数据复制方法 -

*   SAP LT 复制方法
*   ETL 工具 SAP 业务对象数据服务 (BODS) 方法
*   直接提取器连接方法 (DXC)

## SAP LT 复制方法

SAP Landscape Transformation (SLT) 复制是 HANA 系统中基于触发器的数据复制方法。它是从 SAP 和非 SAP 源复制实时数据或基于计划的复制的完美解决方案。它有 SAP LT Replication 服务器，负责处理所有触发器请求。复制服务器可以作为独立服务器安装，也可以在任何装有 SAP NW 7.02 或更高版本的 SAP 系统上运行。

HANA DB 和 ECC 事务系统之间存在可信的 RFC 连接，可在 HANA 系统环境中实现基于触发器的数据复制。

## ETL SAP 数据服务复制

基于 SAP HANA ETL 的复制使用 SAP 数据服务将数据从 SAP 或非 SAP 源系统迁移到目标 HANA 数据库。BODS系统是一个ETL工具，用于从源系统提取、转换和加载数据到目标系统。

它可以读取应用层的业务数据。您需要在数据服务中定义数据流，计划复制作业，并在数据服务设计器中的数据存储中定义源和目标系统。

## 直接提取器连接方法 (DXC)

直接提取器连接数据复制通过与 SAP HANA 的简单 HTTP(S) 连接，重用 SAP Business Suite 系统中内置的现有提取、转换和加载机制。它是一种批量驱动的数据复制技术。它被认为是一种提取、转换和加载的方法，但数据提取的能力有限。

DXC 是一个批处理驱动的过程，在许多情况下，以一定的时间间隔使用 DXC 提取数据就足够了。您可以设置批处理作业执行的时间间隔，例如每 20 分钟一次。在大多数情况下，使用这些批处理作业以特定的时间间隔提取数据就足够了。

您可以在我们的 SAP HANA 教程中查看有关数据配置的完整详细信息 -

[https://www.tutorialspoint.com/sap_hana/data_replication_overview.htm](/sap_hana/data_replication_overview.htm)