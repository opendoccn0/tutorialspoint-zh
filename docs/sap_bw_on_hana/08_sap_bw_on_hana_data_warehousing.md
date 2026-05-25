# SAP BW on HANA - BW 数据仓库

* * *

BI 对象被划分为多个 BI 内容区域，以便可以有效地使用它们。这包括组织中所有关键模块的内容区域 - SCM、CRM、HR、财务管理、产品生命周期、行业解决方案、非 SAP 数据源等。

## 星型模式和扩展星型模式

在扩展星型模式中，事实表连接到维度表，维度表连接到SID表。SID表连接到主数据表。在扩展星型模式中，事实表和维度表位于立方体内部；但是，SID 表位于多维数据集之外。当您将事务数据加载到 Info 立方体时，会根据 SID 生成 Dim Id，并且这些 Dim Id 将在事实表中使用。

在扩展星型模式中，一个事实表可以连接16个维表，每个维表最多分配248个SID表。SID表也称为特征，每个特征可以有主数据表，如ATTR、文本等。

**ATTR** - 用于存储所有属性数据。

**文本**- 用于存储多种语言的描述。

![星型模式和扩展星型模式](img/615015f3a961a4116bc1cefe68cd37db.png)

## 信息区域和信息对象

**InfoObject**被称为 SAP BI 中的最小单元，用于 InfoProvider、DSO、Multi Provider 等。每个 InfoProvider 包含多个 InfoObject。

InfoObject 在报告中用于分析存储的数据并向决策者提供信息。InfoObjects 可以分为以下几类 -

*   客户、产品等特征
*   单位如销售数量、货币等。
*   总收入、利润等关键数据。
*   时间特征，如年、季度等。

InfoObject 在 InfoObject 目录中创建。InfoObject 可以分配给不同的 Info Catalog。

**SAP BI 中的InfoArea**用于将类似类型的对象分组在一起。InfoArea用于管理InfoCube和InfoObject。每个 InfoObject 都驻留在 InfoArea 中，您可以在用于将类似文件保存在一起的文件夹中定义它。

### 转型过程

转换过程用于执行数据整合、清理和数据集成。当数据从一个 BI 对象加载到另一 BI 对象时，就会对数据应用转换。转换用于将源字段转换为目标对象格式。