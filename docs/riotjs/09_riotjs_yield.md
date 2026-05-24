# RIOT.JS - 产量

* * *

Yield 是一种将外部 html 内容放入 RIOT 标签的机制。有多种方法可以实现收益。

*   **Simple Yield** - 如果我们想替换标签中的单个占位符。然后使用这个机制。

```
<custom3Tag>
   Hello <yield/>
</custom3Tag>

```

```
<custom3Tag><b>User</b></custom3Tag>

```

*   **Multiple Yield** - 如果我们想替换标签中的多个占位符。然后使用这个机制。

```
<custom4Tag>
   <br/><br/>
   Hello
   <yield from = "first"/>
   <br/><br/>
   Hello 
   <yield from = "second"/>
</custom4Tag>

```

```
<custom4Tag>
   <yield to = "first">User 1</yield>
   <yield to = "second">User 2</yield>
</custom4Tag>  

```

## 例子

以下是完整的示例。

### 自定义3Tag.tag

```
<custom3Tag>
   Hello <yield/>
</custom3Tag>

```

### 自定义4Tag.tag

```
<custom4Tag>
   <br/><br/>
   Hello
   <yield from = "first"/>
   <br/><br/>
   Hello 
   <yield from = "second"/>
</custom4Tag>

```

### 定制3.htm

```
<html>
   <head>
      <script src = "https://cdnjs.cloudflare.com/ajax/libs/riot/3.13.2/riot+compiler.min.js"></script>
   </head>
   <body>
      <custom3Tag><b>User</b></custom3Tag>
      <custom4Tag>
         <yield to = "first">User 1</yield>
         <yield to = "second">User 2</yield>
      </custom4Tag>   
      <script src = "custom3Tag.tag" type = "riot/tag"></script>
      <script src = "custom4Tag.tag" type = "riot/tag"></script>
      <script>
         riot.mount("custom3Tag");
         riot.mount("custom4Tag");
      </script>
   </body>
</html>

```

这将产生以下结果 -

[/riotjs/src/custom3.htm](/riotjs/src/custom3.htm)