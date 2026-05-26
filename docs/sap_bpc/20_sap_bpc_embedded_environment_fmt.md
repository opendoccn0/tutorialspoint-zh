# SAP BPC - 嵌入式环境

---

`BPC` 嵌入式模型基于业务仓库集成规划 (`BW-IP`)，其中直接使用 `BW` 对象。该模型与标准模型不同，包括对所有社区用户的数据访问。对于嵌入式设计模型，使用的初始版本是 `SAP BW` 集成规划和规划应用程序套件，即 `BW-IP` 和 `PAK`。

该模型提供了不同级别的数据访问，其中应用程序可以访问来自主机 `EDW` 环境的主数据和事务数据。在嵌入式模型中，它允许轻松访问主机 `BW` 内的事务和主数据，并且该数据与许多其他用户共享并由管理员组控制。

在嵌入式模型中，从旧版本的 `BW-IP` 迁移到此数据模型相对容易，并且从早期版本（例如 `BPC 10.0` 及更早版本）的迁移被视为新的实现。

简而言之，您可以说在嵌入式模型中，可以将任意数量的 `InfoProvider` 分配给单个 `BPC` 模型/应用程序。

以下是 `BPC 10.1` 嵌入式模型提供的主要特性和功能 -

*   它使用异常实时 `SAP HANA` 功能，因此通过规划应用程序套件保障 `SAP HANA` 性能。使用 `SAP HANA` 可以执行某些规划功能，例如复制、分发等。

*   `BPC` 集成规划支持使用实时 `InfoProvider` 和聚合级别。

*   嵌入式模型支持 `SAP BW` 查询，您可以直接在 `Microsoft Office` 的 `SAP EPM` 加载项中执行这些查询。

*   嵌入式模型提供审计功能，允许创建各种审计报告和使用业务流程。

## SAP BW 集成规划

`SAP BW` 集成规划 (`SAP BW Integrated Planning`) 为 `BPC` 专家提供了创建和操作规划场景的基础设施。这包括从常见的数据输入流程到复杂的规划情况的规划。

### SAP BW-IP 规划模型

`BW-IP` 中的规划模型包括 -

*   数据存储在 `InfoProviders` for Planning 中。

*   数据的结构化视图包括聚合级别、多提供商和特征关系。

*   更改数据包括规划功能、规划顺序、输入就绪查询形式的手动规划以及流程链。

*   实用程序，即可在查询和规划功能中使用的过滤器。

*   集中保护数据。

## BW 建模中的工具

以下工具可用于模型规划场景 -

*   `Eclipse` 中的 `BW` 建模工具和 `Data Warehousing Workbench` 用于在 `BW` 中创建数据模型。

*   规划建模器用于对规划特定的元数据对象进行建模。

*   `Eclipse` 中的 `BW` 建模工具以及 `BEx` 查询设计器可手动输入计划数据。

*   `BEx` Web 应用程序设计器或 `BEx` 分析器（`Excel` 应用程序）用于创建规划应用程序。

*   在 Web 上或在 `BEx` 分析器中执行以手动输入数据的应用程序。

## 在 SAP BW 中创建数据模型

交易代码：`RSA1`

![SAP BW](img/8aca8480d011b3d8e01c1cc2b5f611cb.png)

数据模型在 `SAP BW` 中被定义为信息立方体，由事实表和维度表组成。

**创建 `InfoCube`** - 首先创建一个信息区域，它是 `InfoCube` 的构建块。

![SAP BW](img/460598f92eb561e9a5c36b6213e77df1.png)

输入信息区域的名称和描述，然后单击“确定”。

![SAP BW](img/6ff5ef5b322b4ace79c5ef3d92cde83f.png)

接下来创建 `InfoObject` 目录 (`InfoObject Catalog`)，用于定义不同类型对象的特征和关键数字。转到屏幕左侧的 `InfoObjects`。选择上面创建的信息区域 → 创建 `InfoObject` 目录。

![SAP BW](img/97c0db995688e3e98376f72692d93992.png)

输入 `InfoObject Catalog`、`InfoObject Type` 的名称和描述，然后单击“创建 (`F5`)”。

![SAP BW](img/ce1a9596da545f4ccc2fa4505801fe1c.png)

现在验证并激活 `IOC_Demo_CH` 以检查 `InfoObject Catalog`。

![SAP BW](img/af98a3c5459608d9a1f5705fa466d4c7.png)

要激活 `InfoObject Catalog`，请转到激活图标。

![SAP BW](img/179cb1dec8fe8c80064b8cadfdddf893.png)

![SAP BW](img/f6c4cf3a58cf2551066fd6a446bb5b63.png)

同样，您可以创建 `InfoObject Catalog` 来保存关键数据。

让我们创建 `InfoObject`。右键单击 `InfoObject Catalog` `IOC_demo_CH` 并选择创建 `InfoObject`。输入 `InfoObject` 的名称和描述。

![SAP BW](img/8da559646d78c3720a4fea1d005d6cee.png)

单击“继续”。

![SAP BW](img/03d0b6e6ebe53d53a3e35beec867c1c0.png)

选择数据类型，字符和长度为15。然后单击“属性”选项卡。

![SAP BW](img/0822eb44a93ba3c345c2120430027f4d.png)

输入属性名称并单击“创建”。

![SAP BW](img/be1c96726fda150baf42f9c239298952.png)

选择创建属性作为特征，然后单击“创建”图标。

![SAP BW](img/0b373532bba59afc49cb8eaf89aa3473.png)

选择“字符”作为数据类型，长度选择 30。请注意，“仅属性”选项会自动选中。单击底部的绿色勾号。

![SAP BW](img/07155a1d9825085bca6c37f73a6e3763.png)

单击“检查并激活”选项以验证并激活特征。

![SAP BW](img/50d461020adf8d86bc77796afc41a74f.png)

同样，您可以为关键指标创建 `InfoObject`。

为特征和关键指标定义 `InfoObject` 后，创建 `InfoCube`。

右键单击 `Info Provider` `Demo` → 创建 `InfoCube`。

![SAP BW](img/0aca1e0916817d502ed5a9e9fd868986.png)

输入 `InfoCube` 的名称，选择 `InfoCube` 的描述标准，然后点击“创建”。

![SAP BW](img/ea0398449333a67043f04346388f4f63.png)

从模板表中选择特征并使用箭头将其移动到结构表。单击“维度”选项卡将这些特征分配给维度。

单击“创建”并添加维度描述。分配所有特征和关键数字后，验证并激活 `InfoCube`。