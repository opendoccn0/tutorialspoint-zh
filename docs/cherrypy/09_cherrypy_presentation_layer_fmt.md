# CherryPy - 表示层

表示层确保通过它的通信以预期的接收者为目标。CherryPy 通过各种模板引擎维护表示层的工作。

模板引擎在业务逻辑的帮助下获取页面的输入，然后将其处理到仅针对目标受众的最终页面。

## Kid——模板引擎

`Kid`是一个简单的模板引擎，其中包括要处理的模板的名称（这是强制性的）和渲染模板时要传递的数据的输入。

第一次创建模板时，Kid 创建一个 Python 模块，该模块可以用作模板的缓存版本。

`Kid.Template`函数返回模板类的实例，可用于呈现输出内容。

模板类提供以下命令集 -

| 序列号 | 命令与说明 |
| :--- | :--- |
| 1. | `serialize()` 它将输出内容作为字符串返回。 |
| 2. | `generate()` 它将输出内容作为迭代器返回。 |
| 3. | `write()` 它将输出内容转储到文件对象中。 |

这些命令使用的参数如下 -

| 序列号 | 参数与说明 |
| :--- | :--- |
| 1. | `encoding` 它告知如何对输出内容进行编码 |
| 2. | `prologue` 它是一个布尔值，告诉 XML prolog 或 Doctype |
| 3. | `output` 这种类型的序列化用于呈现内容 |

### 例子

让我们举个例子来了解`Kid`是如何工作的 -

```html
<!DOCTYPE html PUBLIC "-//W3C//DTD HTML 4.01//EN" "http://www.w3.org/TR/html4/strict.dtd">
<html xmlns:py = "http://purl.org/kid/ns#">
   <head>
      <title>${title}</title>
      <link rel = "stylesheet" href = "style.css" />
   </head>

   <body> 
      <p>${message}</p>
   </body>
</html>
```

保存文件后的下一步是通过 Kid 引擎处理模板。

```python
import kid

params = {'title': 'Hello world!!', 'message': 'CherryPy.'}
t = kid.Template('helloworld.kid', **params)
print t.serialize(output='html')
```

## Kid 的属性

以下是 Kid 的属性 -

### 基于 XML 的模板语言

它是一种基于 XML 的语言。Kid 模板必须是具有正确命名约定的格式良好的 XML 文档。

Kid 在 XML 元素中实现属性，以更新底层引擎到达该元素时要遵循的操作。为了避免与 XML 文档中的其他现有属性重叠，Kid 引入了自己的命名空间。

```xml
<p py:if = "...">...</p>
```

### 变量替换

Kid 附带了一个变量替换方案和一个简单的方法 - `${variable-name}`。

变量可以用在元素的属性中，也可以用作元素的文本内容。Kid 每次执行时都会评估该变量。

如果用户需要将文字字符串输出为 `${something}`，则可以使用变量替换（通过加倍美元符号）对其进行转义。

### 条件语句

为了在模板中切换不同的情况，使用以下语法 -

```xml
<tag py:if = "expression">...</tag>
```

这里，`tag` 是元素的名称，例如 `DIV` 或 `SPAN`。

该表达式是 Python 表达式。如果作为布尔值其计算结果为 `True`，则该元素将包含在输出内容中，否则它将不会成为输出内容的一部分。

### 循环机制

为了循环 Kid 中的元素，使用以下语法 -

```xml
<tag py:for = "expression">...</tag>
```

这里，`tag`是元素的名称。该表达式是一个 Python 表达式，例如 `[...]` 中的值。

### 例子

以下代码显示了循环机制的工作原理 -

```html
<!DOCTYPE html PUBLIC "-//W3C//DTD HTML 4.01//EN" "http://www.w3.org/TR/html4/strict.dtd">
<html>
   <head>
      <title>${title}</title>
      <link rel = "stylesheet" href = "style.css" />
   </head>

   <body>
      <table>
         <caption>A few songs</caption>
         <tr>
            <th>Artist</th>
            <th>Album</th>
            <th>Title</th>
         </tr>

         <tr py:for = "info in infos">
            <td>${info['artist']}</td>
            <td>${info['album']}</td>
            <td>${info['song']}</td>
         </tr>
      </table>
   </body>
</html>
```

```python
import kid

params = discography.retrieve_songs()
t = kid.Template('songs.kid', **params)
print t.serialize(output='html')
```

上述具有循环机制的代码的`输出`如下 -

![循环输出](img/0da2f5ffc2a84bcba86489361857660c.png)