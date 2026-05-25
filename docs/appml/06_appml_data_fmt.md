# AppML - 数据

***

AppML 提供了多种方法来获取要在 html 页面上显示的数据。我们需要向 `appml-data` 属性传递相关值。以下是在 AppML 应用程序中访问数据的方法。

*   使用 JavaScript 变量
*   使用 JSON 文件
*   使用文本文件
*   使用 XML 文件
*   使用数据库

在以下部分中，我们将通过几个示例来演示如何访问 AppML 应用程序中的数据。

## 访问数据

以下是访问数据的方法及其描述的列表。

| 编号 | 数据文件和描述 |
| --- | --- |
| 1 | [使用对象](/appml/appml_object.htm)使用 javascript 对象来显示记录。 |
| 2 | [使用 Json](/appml/appml_json.htm)使用 json 文件来显示记录。 |
| 3 | [使用文本](/appml/appml_text.htm)使用基于 CSV 的文本文件来显示记录。 |
| 4 | [使用XML](/appml/appml_xml.htm)使用 XML 文件显示记录。 |

## 使用数据库

`appml-data` 可以传递一个服务器 `url`，它从数据库获取数据并以 `json`/`xml` 格式返回数据。