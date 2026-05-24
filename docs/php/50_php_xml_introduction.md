# PHP-XML 简介

* * *

## 什么是XML？

XML 是一种在网络上共享数据的标记语言，XML 既适合人类可读，也适合机器可读。可共享 xml 的示例是 RSS 源。XML 解析器对于使用 Web 浏览器读取和更新数据非常有用。

## XML 的类型

*   基于树
*   基于事件

## XML 解析扩展

XML 解析扩展是基于 libxml 的作品。php 核心中提供了以下 xml 解析器。

*   简单的 XML 解析器
*   DO XML 解析器
*   XML解析器
*   XML阅读器

## 简单的 XML 解析器

简单 XML 解析器也称为基于树的 XML 解析器，它将解析简单的 XML 文件。简单的 XML 解析将调用 simplexml_load_file() 方法来从特定路径访问 xml。

## DOM解析器

DOM解析器也称为复杂节点解析器，用于解析高度复杂的XML文件。它用作修改XML文件的接口。DOM 解析器已使用 UTF-8 字符编码进行编码。

## XML解析

XML 解析基于SAX 解析。它比上述所有解析器更快。它将创建 XML 文件并解析 XML。XML 解析器采用 ISO-8859-1、US-ASCII 和 UTF-8 字符编码进行编码。

## XML阅读器

XML Reader 解析也称为 Pull XML 解析。它用于以更快的方式读取 XML 文件。它可以通过 XML 验证处理高度复杂的 XML 文档。