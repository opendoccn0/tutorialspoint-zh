# SAP IDT - 概述和用户界面

信息设计工具 (`IDT`) 是一种 `Business Objects` 设计工具，它使用 `OLAP` 和关系连接从不同数据源提取数据以创建 `Universe`。在创建 `Universe` 时可以传递不同的 `Universe` 参数。

`Universe` 被称为维度和对象的逻辑集合，允许业务用户分析业务数据。对象和维度代表不同的层次结构、度量、自定义计算和属性。

`Universe` 可以在 `SQL Server`、`Oracle` 等关系数据库之上创建，也可以在 `SAP Business Warehouse (BW)` 系统中的 `InfoCube` 之上创建。可以为这些数据源创建不同类型的连接，例如个人连接、共享连接和公共连接。分别根据数据源（关系型和 `OLAP`）生成 `SQL` 或 `MDX` 语句。

使用 `IDT` 创建的 `Universe` 可以与 `Business Objects` 中的不同报告工具一起使用。当 `Universe` 发布到中央存储库时，它可以在以下报告和仪表板工具中使用：
*   SAP 业务对象 Web 智能 (`WebI`)
*   SAP Business Objects Dashboard Designer（以前称为 `Xcelsius`）
*   SAP 业务对象水晶报表
*   SAP 业务对象资源管理器

![用户界面](img/148c925160c66eebd0c675f3dc7cd67a.png)

## 设计宇宙时 IDT 中的不同组件

`OLAP` 或与数据源的关系连接：
*   从关系数据库或多维数据集提取表和联接。
*   从提取的表和联接构建数据基础。
*   从数据基础层创建元数据对象，这些对象在业务层中进行管理。
*   使用 `Universe` 参数并共享 `Universe` 中的资源。
*   发布包含业务层、数据基础和与数据库的 `Universe` 连接的 `Universe`。

`Universe` 可以发布到中央存储库，以供其他 `SAP Business Objects` 报告应用程序使用。

安全配置文件用于提供对 `Universe` 数据和元数据对象的访问。

`IDT` 主要由希望根据存储在不同数据源中的数据创建分析报告的应用程序管理员和报告开发人员使用。要在 `Universe` 之上创建报告，一个人需要对 `IDT` 工具的技术理解和数据仓库的功能知识。