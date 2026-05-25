# Apache Xerces - XML 解析器

* * *

## 什么是 Apache Xerces2？

Xerces2 是一个基于 Java 的处理器，为以下 XML 解析 API 标准提供标准接口和实现 -

*   文档对象模型 (DOM) 第 3 级

*   XML 的简单 API (SAX) 2.0.2

*   XML 流式 API (StAX) 1.0 事件 API

*   用于 XML 处理的 Java API (JAXP) 1.4

## 什么是 XML 解析？

解析 XML 是指通过 XML 文档以一种或另一种方式访问​​数据或修改数据。

## 什么是 XML 解析器？

XML 解析器提供了一种访问或修改 XML 文档中存在的数据的方法。Java 提供了多种解析 XML 文档的选项。以下是常用于解析 XML 文档的各种类型的解析器。

*   **Dom Parser** - 通过加载文档的完整内容并在内存中创建其完整的层次结构树来解析文档。

*   **SAX 解析器**- 根据基于事件的触发器解析文档。不将完整文档加载到内存中。

*   **StAX Parser** - 以与 SAX 解析器类似的方式解析文档，但以更有效的方式。

现在，我们将在后续章节中使用 Apache Xerces 库详细说明每个解析器。