# DOM-实体对象

实体接口表示 XML 文档中已解析或未解析的已知实体。从`Node`继承的`nodeName`属性包含实体的名称。

`Entity`对象没有任何父节点，其所有后继节点都是只读的。

## 属性

下表列出了`Entity`对象的属性：

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| [`inputEncoding`](/dom/dom_entity_inputencoding.htm) | DOM字符串 | 这指定外部解析实体使用的编码。如果它是来自内部子集的实体或者未知，则其值为`null`。 |
| [`notationName`](/dom/dom_entity_notationname.htm) | DOM字符串 | 对于未解析的实体，它给出符号的名称，对于已解析的实体，其值为`null`。 |
| [`publicId`](/dom/dom_entity_publicid.htm) | DOM字符串 | 它给出与实体关联的公共标识符的名称。 |
| [`systemId`](/dom/dom_entity_systemid.htm) | DOM字符串 | 它给出与实体关联的系统标识符的名称。 |
| [`xmlEncoding`](/dom/dom_entity_xmlencoding.htm) | DOM字符串 | 它给出了作为外部解析实体的文本声明的一部分包含的 XML 编码，否则为`null`。 |
| [`xmlVersion`](/dom/dom_entity_xmlversion.htm) | DOM字符串 | 它给出作为外部解析实体的文本声明的一部分包含的 XML 版本，否则为`null`。 |