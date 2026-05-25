# 从 Excel 工作簿中提取数据

* * *

您可以使用 Data Services 中的文件格式将 Microsoft Excel 工作簿用作数据源。Excel 工作簿应可在 Windows 文件系统或 Unix 文件系统上使用。

| 先生。 | 访问和描述 |
| 1 | **在对象库中，单击*“格式”*选项卡。**Excel 工作簿形式描述了 Excel 工作簿中定义的结构（以 .xls 扩展名表示）。您可以在对象库中存储 Excel 数据范围的格式模板。您可以使用模板来定义数据流中特定源的格式。SAP Data Services 仅将 Excel 工作簿作为源（而不是目标）进行访问。 |

右键单击**“新建”**选项并选择**“Excel 工作簿”**，如下面的屏幕截图所示。

![Excel工作簿](img/073a3aa4c44c67ab1bc28e30a95a2820.png)

## 从 XML 文件 DTD、XSD 中提取数据

您还可以导入 XML 或 DTD 架构文件格式。

**步骤 1** - 转到本地对象库 → 格式选项卡 → 嵌套架构。

![嵌套模式](img/3a907aead6372cf03855d1c7fbbfd70b.png)

**步骤 2** - 指向**新建**（您可以选择 DTD 文件或 XML 架构或 JSON 文件格式）。输入文件格式的名称并选择要导入的文件。单击“确定”。

## 从 COBOL Copybook 中提取数据

您还可以导入 COBOL copybook 中的文件格式。转到本地对象库 → 格式 → COBOL Copybooks。

![设置 COBOL Copybook 格式](img/416e9c36512b9c1c95645bf0c48b84b9.png)