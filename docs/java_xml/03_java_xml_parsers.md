# Java XML - 解析器

* * *

XML 解析是指通过 XML 文档来访问或修改数据。

## 什么是 XML 解析器？

XML 解析器提供了一种访问或修改 XML 文档中的数据的方法。Java 提供了多种解析 XML 文档的选项。以下是常用于解析 XML 文档的各种类型的解析器。

*   **Dom Parser** - 通过加载文档的完整内容并在内存中创建其完整的层次结构树来解析 XML 文档。

*   **SAX 解析器**- 在基于事件的触发器上解析 XML 文档。不将完整文档加载到内存中。

*   **JDOM 解析器**- 以与 DOM 解析器类似的方式解析 XML 文档，但方式更简单。

*   **StAX Parser** - 以与 SAX 解析器类似的方式解析 XML 文档，但更有效。

*   **XPath 解析器**- 基于表达式解析 XML 文档，并与 XSLT 广泛结合使用。

*   **DOM4J Parser** - 使用 Java Collections Framework 解析 XML、XPath 和 XSLT 的 java 库。它提供对 DOM、SAX 和 JAXP 的支持。

有 JAXB 和 XSLT API 可用于以面向对象的方式处理 XML 解析。我们将在本教程的后续章节中详细阐述每个解析器。