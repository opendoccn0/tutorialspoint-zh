# Apache Xerces - XML 概述

* * *

## 什么是XML？

XML 是一种简单的基于文本的语言，旨在以纯文本格式存储和传输数据。它代表可扩展标记语言。以下是 XML 的一些显着特征。

*   XML 是一种标记语言。

*   XML 是一种像 HTML 一样基于标签的语言。

*   XML 标签不像 HTML 那样是预定义的。

*   您可以定义自己的标签，这就是它被称为可扩展语言的原因。

*   XML 标签被设计为具有自描述性。

*   XML 是针对数据存储和传输的 W3C 建议。

## 例子

```
<?xml version = "1.0"?>
<Class>
   <Name>First</Name>
   <Sections>

      <Section>
         <Name>A</Name>
         <Students>
            <Student>Rohan</Student>
            <Student>Mohan</Student>
            <Student>Sohan</Student>
            <Student>Lalit</Student>
            <Student>Vinay</Student>
         </Students>
      </Section>

      <Section>
         <Name>B</Name>
         <Students>
            <Student>Robert</Student>
            <Student>Julie</Student>
            <Student>Kalie</Student>
            <Student>Michael</Student>				
         </Students>
      </Section>

   </Sections>
</Class>

```

## 优点

以下是 XML 提供的优点 -

*   **与技术无关**- 作为纯文本，XML 与技术无关。它可以被任何技术用于数据存储和传输目的。

*   **人类可读**- XML 使用简单的文本格式。它是人类可读和可理解的。

*   **可扩展**- 在 XML 中，可以非常轻松地创建和使用自定义标签。

*   **允许验证**- 使用 XSD、DTD 和 XML 结构可以轻松验证。

## 缺点

以下是 XML 使用的缺点 -

*   **冗余语法**- 通常 XML 文件包含大量重复术语。

*   **详细**- 作为一种详细语言，XML 文件大小会增加传输和存储成本。