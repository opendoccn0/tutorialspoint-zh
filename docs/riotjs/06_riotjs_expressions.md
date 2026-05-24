# RIOT.JS - 表达式

* * *

RIOT js 使用 {} 来定义表达式。RIOT js 允许以下类型的表达式。

*   **简单表达式**- 定义变量并在标签内使用。

```
<customTag>
   <h1>{title}</h1>
   <script>
      this.title = "Welcome to TutorialsPoint.COM";
   </script>
</customTag>

```

*   **评估表达式**- 在操作中使用时评估变量。

```
<customTag>
   <h2>{val * 5}</h2>
   <script>
      this.val = 4;
   </script>
</customTag>

```

*   **从选项对象获取值**- 获取通过属性传递给标签的值。

## 例子

以下是上述概念的完整示例。

### 自定义标签.tag

```
<customTag>
   <h1>{title}</h1>
   <h2>{val * 5}</h2>
   <h2>{opts.color}</h2>
   <script>
      this.title = "Welcome to TutorialsPoint.COM";
      this.val = 4;
   </script>
</customTag>

```

### 索引.htm

```
<!DOCTYPE html>
<html>
   <head>
      <script src = "https://cdnjs.cloudflare.com/ajax/libs/riot/3.13.2/riot+compiler.min.js"></script>
   </head>
   <body>
      <customTag color="red"></customTag>
      <script src = "customTag.tag" type = "riot/tag"></script>
      <script>
         riot.mount("customTag");
      </script>
   </body>
</html>

```

这将产生以下结果 -

[/riotjs/src/riotjs_expressions.htm](/riotjs/src/riotjs_expressions.htm)