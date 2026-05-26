# DOM - 处理指令对象

---

`ProcessingInstruction`提供特定于应用程序的信息，该信息通常包含在 XML 文档的序言部分中。

处理指令 (PI) 可用于将信息传递给应用程序。PI 可以出现在文档中标记之外的任何位置。它们可以出现在序言中，包括文档类型定义 (DTD)、文本内容或文档之后。

PI 以特殊标签`<?`并以`?>`结尾。遇到字符串`?>`后，内容处理立即结束。

## 属性

下表列出了`ProcessingInstruction`对象的属性-

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| [数据](/dom/dom_processinginstruction_data.htm) | DOM字符串 | 它是一个描述应用程序要在`?>`之前处理的信息的字符。 |
| [目标](/dom/dom_processinginstruction_target.htm) | DOM字符串 | 这标识了指令或数据所针对的应用程序。 |