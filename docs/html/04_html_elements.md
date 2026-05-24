# HTML - 元素

* * *

**HTML 元素**由起始标签定义。如果元素包含其他内容，它以结束标签结尾，其中元素名称前面有一个正斜杠，如下所示，其中有几个标签 -

| 开始标签 | 内容 | 结束标签 |
| <p> | 这是段落内容。 | </p> |
| <h1> | 这是标题内容。 | </h1> |
| <div> | 这是分部内容。 | </div> |
| <br/> |  |  |

所以这里**<p>....</p>**是一个 HTML 元素，**<h1>...</h1>**是另一个 HTML 元素。有一些 HTML 元素不需要关闭，例如**<img.../>**、**<hr />**和**<br />**元素。这些被称为**空元素**。

HTML 文档由这些元素组成的树组成，它们指定应如何构建 HTML 文档，以及应将哪种内容放置在 HTML 文档的哪个部分。

## HTML 标签与元素

*HTML 元素由起始标记*定义。如果元素包含其他内容，则以*结束标记*结束。

例如，**<p>**是段落的开始标记，**</p>**是同一段落的结束标记，但**<p>This is paragraph</p>**是段落元素。

## 嵌套 HTML 元素

非常允许将一个 HTML 元素保留在另一个 HTML 元素中 -

### 例子

[*现场演示*](http://tpcg.io/RWo6kx) *```
<!DOCTYPE html>
<html>

   <head>
      <title>Nested Elements Example</title>
   </head>

   <body>
      <h1>This is <i>italic</i> heading</h1>
      <p>This is <u>underlined</u> paragraph</p>
   </body>

</html>

```

这将显示以下结果 -

[/html/src/nested_html_elements.htm](/html/src/nested_html_elements.htm)*