# XQuery - XPath

* * *

XQuery 与 XPath 兼容。它使用 XPath 表达式来限制 XML 集合的搜索结果。有关如何使用 XPath 的更多详细信息，请参阅我们的[XPath 教程](/xpath/index.htm)。

回想一下我们之前用来获取书籍列表的以下 XPath 表达式。

```
doc("books.xml")/books/book

```

## XPath 示例

我们将使用 books.xml 文件并向其应用 XQuery。

### 书籍.xml

```
<?xml version="1.0" encoding="UTF-8"?>
<books>

   <book category="JAVA">
      <title lang="en">Learn Java in 24 Hours</title>
      <author>Robert</author>
      <year>2005</year>
      <price>30.00</price>
   </book>

   <book category="DOTNET">
      <title lang="en">Learn .Net in 24 hours</title>
      <author>Peter</author>
      <year>2011</year>
      <price>40.50</price>
   </book>

   <book category="XML">
      <title lang="en">Learn XQuery in 24 hours</title>
      <author>Robert</author>
      <author>Peter</author> 
      <year>2013</year>
      <price>50.00</price>
   </book>

   <book category="XML">
      <title lang="en">Learn XPath in 24 hours</title>
      <author>Jay Ban</author>
      <year>2010</year>
      <price>16.50</price>
   </book>

</books>

```

我们在这里给出了 XQuery 语句的三个版本，它们实现了显示价格值大于 30 的书名的相同目标。

### XQuery – 版本 1

```
(: read the entire xml document :)
let $books := doc("books.xml")

for $x in $books/books/book
where $x/price > 30
return $x/title

```

### 输出

```
<title lang="en">Learn .Net in 24 hours</title>
<title lang="en">Learn XQuery in 24 hours</title>

```

### XQuery – 版本 2

```
(: read all books :)
let $books := doc("books.xml")/books/book

for $x in $books
where $x/price > 30
return $x/title

```

### 输出

```
<title lang="en">Learn .Net in 24 hours</title>
<title lang="en">Learn XQuery in 24 hours</title>

```

### XQuery – 版本 3

```
(: read books with price > 30 :)
let $books := doc("books.xml")/books/book[price > 30]

for $x in $books
return $x/title

```

### 输出

```
<title lang="en">Learn .Net in 24 hours</title>
<title lang="en">Learn XQuery in 24 hours</title>

```

### 验证结果

要验证结果，请将*books.xqy的内容（在*[环境设置](/xquery/xquery_environment.htm)章节中给出）替换为上面的 XQuery 表达式并执行 XQueryTester java 程序。