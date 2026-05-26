# SAP BW - 信息区域、对象和目录

在本章中，我们将详细讨论一些 SAP BW 组件，称为 `InfoArea`、`InfoObject` 和 `Catalog`。

## SAP BI 中的信息区域

SAP BI 中的 `InfoArea` 用于将类似类型的对象分组在一起。`InfoArea` 用于管理 `InfoCube` 和 `InfoObject`。每个 `InfoObject` 都驻留在 `InfoArea` 中，您可以在用于将类似文件保存在一起的文件夹中定义它。

### 如何创建信息区？

要创建信息区域，请转到 `RSA1` 工作台。**T 代码：`RSA1`**

![SAP BI 中的信息区域](img/3dff479ff11477e52dc77fb15edb4633.png)

转到**“建模”选项卡→“信息提供者”。右键单击 Context → 创建 `InfoArea`**。

![创建信息区](img/3f0db575b3b906102dc0722bd22e6001.png)

输入 `InfoArea` 的名称和描述，单击继续。

![编辑信息区](img/caaf0d0d3a2bf5c3875af025e735e55e.png)

创建的 `InfoArea` 将显示在底部。

![创建信息区](img/7fe1ac288ea83aec4ecf138ca06f5fd6.png)

## 如何创建 InfoObject 和 InfoObject 目录？

`InfoObject` 被称为 SAP BI 中的最小单元，用于 `InfoProvider`、`DSO`、多提供程序等。每个 `InfoProvider` 包含多个 `InfoObject`。

`InfoObject` 在报告中用于分析存储的数据并向决策者提供信息。`InfoObject` 可以分为以下几类：

*   客户、产品等特征
*   单位如销售数量、货币等。
*   总收入、利润等关键数据
*   时间特征，例如年、季度等。

`InfoObject` 在 `InfoObject` 目录中创建。`InfoObject` 可以分配给不同的 `Info Catalog`。

### 创建 InfoObject 目录

**T 代码：`RSA1`**

转到**建模 → `InfoObject` → 右键单击→ 创建 `InfoObject` 目录**。

![创建 InfoObject 目录](img/10ae2a518733a248fb355614bbb8c2bb.png)

输入 `InfoObject` 目录的技术名称和描述。

![编辑 InfoObjects 目录](img/037dec58d470bf56ccba8b828bb6fa0d.png)

**选择 `InfoObject` 类型**- 特征选项按钮 - 这是特征 `InfoObject` 目录。

**关键图**- 这是将要创建的 `InfoObject` 目录。

单击创建按钮。下一步是保存并激活 `InfoObject` 目录。创建一个新的 `InfoObject` 目录，如以下屏幕截图所示：

![信息对象列表](img/cb049d572867789c4baa0c9e6edb9ffe.png)

![编辑 InfoObject 目录](img/a2bbb2b7b5f49ad6680c8d350dc20ff2.png)

### 创建信息对象

要创建具有特征的 `InfoObject`，请转到 `RSA1` 并打开管理工作台。转到**建模 → `InfoObject`**。

选择**我的销售 `InfoObject` 目录 → 右键单击→ 创建 `InfoObject`**。

![我的销售 InfoObject 目录](img/5d8623f737748e3b1288143ed71bfbc1.png)

输入特征的技术名称和描述。如果必须创建的新特性与现有特性具有相同的技术属性，则可以使用参考特性。

您可以将模板特征用于具有现有特征的一些技术属性的新特征。单击继续。

![创造特色](img/4f1a5a7f72fce6873d257149f9c048bd.png)

在下一个窗口中，您将看到 `InfoObject` 的编辑屏幕。`InfoObject` 编辑屏幕有 6 个以下选项卡，这些选项卡也显示在屏幕截图中：

*   一般的
*   商业探索者
*   主数据/文本
*   等级制度
*   属性
*   复利

![对象状态](img/10f5c177997c8f8ee413fad92e57a079.png)

定义所有字段后，单击“保存并激活”。

## 使用关键数字创建 InfoObject

要创建具有特征的 `InfoObject`，请转到 `RSA1` 并打开管理工作台。转到**建模 → `InfoObject`**

![InfoObject 关键数字](img/04f1cc817ba8570cc9356c9fe848ebfe.png)

转到**未分配的关键数字→右键单击→创建 `InfoObject`**。

![信息对象](img/9e9728b417673465030dfa094bbe0cf8.png)

然后你可以：

*   输入技术名称和描述。
*   输入参考关键值
*   输入参考模板并单击继续。

![创建关键数据](img/638b5968505406eec56b6be7dd8ed459.png)

在编辑特征中，定义以下字段：

*   类型/单位
*   聚合
*   附加属性
*   消除

![消除](img/64366d722f2d49daf49481f8697e4c08.png)

单击保存并激活，如以下屏幕截图所示。该 `InfoObject` 将被保存并处于活动状态。

![未分配关键数字](img/0276fd27eac21a2862159c94ae053b5d.png)

## 编辑 InfoObject

您还可以更改 `Administration Workbench` 中的现有 `InfoObject`。选择**要维护的 `InfoObject` → 上下文菜单 → 更改**。您还可以使用工具栏菜单中的“维护 `InfoObject`”图标。

![上下文菜单](img/ee253fc94918d0cc581a622b80a518d7.png)

如果 `InfoObject` 在 `InfoProvider` 中使用，则此功能允许您仅更改 `InfoObject` 的某些属性。您可以更改 `InfoObject` 的文本和含义。具有关键指标的 `InfoObject` – 如果在 `InfoProvider` 中使用关键指标类型、数据类型或关键指标的聚合，则不可能。

您可以使用检查功能来检查不兼容的更改。

![检查功能](img/370dc3a7de57fdb34c45c9d54be884d1.png)