# MongoEngine-Javascript

* * *

MongoEngine 的 QuerySet 对象有**exec_js()**方法，允许在 MongoDB 服务器上执行 Javascript 函数。该函数处理以下参数 -

```
exec_js(code, *field_names, **options)

```

在哪里，

*   **code** - 包含要执行的 Javascript 代码的字符串

*   **fields** - 在你的函数中使用，它将作为参数传递

*   **options** - 您希望函数可用的选项（通过选项对象在 Javascript 中访问）

此外，还为函数的作用域提供了更多变量，如下所示 -

*   **collection** - 对应于 Document 类的集合的名称。这应该用于在 Javascript 代码中从数据库获取 Collection 对象。

*   **query** - QuerySet 对象生成的查询；传递到 Javascript 函数中 Collection 对象的 find() 方法。

*   **options** - 包含传递给 exec_js() 的关键字参数的对象。

请注意，MongoEngine 文档类中的属性可能在数据库中使用不同的名称（使用 Field 构造函数的 db_field 关键字参数进行设置）。

```
class BlogPost(Document):
title = StringField(db_field='doctitle')

```

为此，存在一种机制，可以用 Javascript 代码中的数据库字段名称替换 MongoEngine 字段属性。

访问集合对象上的字段时，请使用方括号表示法，并在 MongoEngine 字段名称前添加波形符 (~) 符号。波浪号后面的字段名称将被转换为数据库中使用的名称。

```
document': doc[~title];

```

请注意，当 Javascript 代码引用嵌入文档上的字段时，应在嵌入文档上的字段名称之前使用 EmbeddedDocumentField 的名称（后跟一个点）。