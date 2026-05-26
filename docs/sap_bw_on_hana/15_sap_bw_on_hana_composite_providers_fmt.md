# SAP BW on HANA - 复合提供商

复合提供者用于使用连接或并集操作来组合多个信息提供者。当您在 HANA 上使用 SAP BW 时，InfoProvider 之一应使用内存数据库，复合提供程序中的数据可用于报告和分析。

当您将 SAP BW 与非 HANA 数据库结合使用时，BWA 是创建复合提供程序的先决条件。复合提供商的主要优点是您可以通过使用 Join 操作组合 InfoProvider 来创建新的复杂业务场景。

## 创建复合提供商

您可以使用事务：`RSLIMOBW`在管理工作台中创建复合提供程序。

### 输入信息并创建

在“复合提供商”屏幕中，输入复合提供商的名称（最多 10 个字符），然后单击“创建”按钮。

![创建复合提供商](img/9439892418788d1f2686185eb6befb08.png)

出现图形建模环境。

### 拖放信息提供者

您可以将所需的 `InfoProvider`（从屏幕左侧的 InfoProvider 树）拖放到建模区域。

![信息提供者](img/fdced333393994be3cd2f0055a2da531.png)

### 定义绑定类型

拖动 `InfoProvider` 时，您可以定义绑定类型 - `Union` 或 `Join`，然后单击“确定”。

![拖动信息提供者](img/61ce08f472d4643c68fd3d88917e6cc7.png)

### 选择和配置字段

接下来是从 `InfoProviders → Composite Provider` 中拖动字段。这些行显示复合提供程序中使用的 `InfoProviders` 字段。当您使用数据绑定作为 `Join` 时，它会标有名称 `Join`。

![综合提供商](img/e674a02e9d32c73ef78e11590a004ad4.png)

您还可以更改字段的名称或添加说明。要更改字段名称，请执行以下操作：右键单击字段名称 → 更改属性 → 更改。

![改变](img/2b5069d46159f4387d597a24ed3597ee.png)

您还可以将特征中的货币或单位分配给关键指标。为此，请转至关键值的上下文菜单 → 更改属性 → 更改。

![改变属性](img/aaae90f84c1d044885358a90deddf207.png)

### 查看与激活

您还可以使用显示 XML 选项查看复合提供程序的 XML 结构。

![XML结构](img/e0e7e1ccc313063a37927ffe861a238d.png)

下一步是激活 `CompositeProvider`。当 `CompositeProvider` 激活时，数据存储在 BW Accelerator 或 SAP HANA 数据库中。

![带宽加速器](img/ea770870e15627fe357f072d7a87185a.png)