# DOM - 文档类型对象

DocumentType对象是访问文档数据的关键，在文档中，`doctype`属性可以具有`null`值或`DocumentType`对象值。这些`DocumentType`对象充当XML文档描述的实体的接口。

## 属性

下表列出了`DocumentType`对象的属性：

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| [`name`](/dom/dom_documenttype_name.htm) | DOM字符串 | 它返回紧邻关键字`!DOCTYPE`旁边的DTD名称。 |
| [`entities`](/dom/dom_documenttype_entities.htm) | 命名节点映射 | 它返回一个`NamedNodeMap`对象，其中包含DTD中声明的一般实体（外部和内部）。 |
| [`notations`](/dom/dom_documenttype_notations.htm) | 命名节点映射 | 它返回一个`NamedNodeMap`，其中包含DTD中声明的符号。 |
| `internalSubset` | DOM字符串 | 它以字符串形式返回内部子集，如果不存在则返回`null`。该内容已被删除。请参阅[规格](https://dom.spec.whatwg.org/#documenttype)。 |
| [`publicId`](/dom/dom_documenttype_publicid.htm) | DOM字符串 | 它返回外部子集的公共标识符。 |
| [`systemId`](/dom/dom_documenttype_systemid.htm) | DOM字符串 | 它返回外部子集的系统标识符。这可能是绝对URI，也可能不是。 |

## 方法

`DocumentType`从其父`Node`继承方法，并实现`ChildNode`接口。