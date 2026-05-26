# DOM - CDATASection 对象

***

在本章中，我们将研究 XML DOM `CDATASection` 对象。XML 文档中的文本是否被解析取决于其声明的内容。如果文本被声明为解析字符数据 (PCDATA)，则解析器会对其进行解析，以将 XML 文档转换为 XML DOM 对象。另一方面，如果文本被声明为未解析的字符数据 (CDATA)，则 XML 解析器不会解析其中的文本。这些不被视为标记，并且不会扩展实体。

使用 `CDATASection` 对象的目的是对包含字符的文本块进行转义，否则这些文本块将被视为标记。`"]]>"`，这是在 CDATA 部分中识别的唯一用于结束 CDATA 部分的分隔符。

`CharacterData.data` 属性保存 CDATA 部分包含的文本。该接口通过 `Text` 接口继承 `CharatcterData` 接口。

> 没有为 `CDATASection` 对象定义方法和属性。它只直接实现 `Text` 接口。