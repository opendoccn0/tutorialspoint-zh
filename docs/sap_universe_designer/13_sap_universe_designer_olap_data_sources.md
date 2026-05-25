# SAP Universe Designer - OLAP 数据源

* * *

您还可以在 OLAP 多维数据集或查询之上创建 Universe。当选择指向 OLAP 多维数据集的连接时，它会自动创建一个 Universe。可以使用连接向导创建与 OALP 数据源的连接。

以下 OLAP 数据源可用于自动创建 OLAP Universe -

*   SAP 业务仓库
*   微软分析服务MSAS
*   海伯利安 Essbase

使用 SAP BW 作为创建 Universe 的 OLAP 数据源时，您可以直接在 Info Cube、Bex 或信息提供程序上创建 Universe。您可以使用标准和事务性信息多维数据集来创建 OLAP Universe，也可以使用虚拟信息多维数据集。

在基于 SAP BW 数据源构建的 OLAP Universe 中，支持不同的 Universe 功能。下表列出了常见支持的功能 -

| 特征（包括时间和单位） | InfoCube/BEx 查询 |
| 层次结构 | InfoCube/BEx 查询 |
| 基本关键数据 | InfoCube/BEx 查询 |
| 导航属性 | 仅 BEx 查询 |
| 显示属性 | InfoCube/BEx 查询 |
| 计算的关键数字/公式 | 仅 BEx 查询 |
| 受限关键数据 | 仅 BEx 查询 |
| 定制结构 | 仅 BEx 查询 |
| 变量 | 仅 BEx 查询 |

您可以看到，与 InfoCube 相比，Bex 查询支持更多的 Universe 功能，并且 InfoCube 需要更多的精力来自定义 Universe。

使用 MSAS 作为数据源时，您可以在下表中查看 OLAP Universe 支持的功能 -

| 立方体 | 支持的 |
| 本地立方体 | 支持的 |
| 虚拟多维数据集 (MSAS 2000) | 支持的 |
| 观点（MSAS 2005） | 支持的 |
| 方面 | 支持的 |
| 虚拟维度 (MSAS 2000) | 支持的 |
| 层次结构 | 支持的 |
| 级别 | 支持的 |
| 等级属性 | 支持的 |
| 属性 (MSAS 2005) | 支持的 |
| 措施 | 支持的 |
| 测量组 (MSAS 2005) | 支持的 |
| 计算的措施 | 支持的 |
| 显示文件夹 (MSAS 2005) | 支持的 |
| 关键绩效指标 (MSAS 2005) | 不支持 |

使用 Hyperion Essbase 作为数据源时，您可以在下表中查看 OLAP Universe 支持的功能 -

| 块存储模式 | 支持的 |
| 聚合存储模式 | 支持的 |
| 混合模式 | 不支持 |
| 别名表 | 支持的 |
| 方面 | 支持的 |
| 属性维度 | 支持的 |
| 重复成员 | 支持的 |
| 几代人 | 支持的 |
| 级别 | 不支持 |
| 用户定义属性 (UDA) | 不支持 |
| 动态时间序列 (DTS) | 不支持 |
| Essbase 集成服务 (EIS) 钻取 | 不支持 |
| 替代变量 | 不支持 |
| 链接分区 | 不支持 |