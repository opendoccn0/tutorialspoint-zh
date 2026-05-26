# RIOT.JS - 有条件的

## 条件

条件是用于显示/隐藏 RIOT 标签元素的构造。以下是 RIOT 支持的三个条件：

*   `if` - 根据传递的值添加/删除元素。

```html
<custom2Tag>
   <h2 if = {showMessage}>Using if!</h2>
   <script>
      this.showMessage = true;      
   </script>
</custom2Tag>
```

*   `show` - 如果传递 `true`，则使用 `style = "display:''"` 显示元素。

```html
<custom2Tag>
   <h2 show = {showMessage}>Using show!</h2>
   <script>
      this.showMessage = true;      
   </script>
</custom2Tag>
```

*   `hide` - 如果传递 `true`，则使用 `style = "display:'none'"` 隐藏元素。

```html
<custom2Tag>
   <h2 show = {showMessage}>Using show!</h2>
   <script>
      this.showMessage = true;      
   </script>
</custom2Tag>
```

## 例子

以下是完整的示例。

### 自定义2Tag.tag

```html
<custom2Tag>
   <h2 if = {showMessage}>Using if!</h2>
   <h2 if = {show}>Welcome!</h1>
   <h2 show = {showMessage}>Using show!</h2>
   <h2 hide = {show}>Using hide!</h2>
   <script>
      this.showMessage = true;
      this.show = false; 
   </script>
</custom2Tag>
```

### 定制2.htm

```html
<!DOCTYPE html>
<html>
   <head>
      <script src = "https://cdnjs.cloudflare.com/ajax/libs/riot/3.13.2/riot+compiler.min.js"></script>
   </head>
   <body>
      <custom2Tag></custom2Tag>
      <script src = "custom2Tag.tag" type = "riot/tag"></script>
      <script>
         riot.mount("custom2Tag");
      </script>
   </body>
</html>
```

这将产生以下结果：

`[/riotjs/src/custom2.htm](/riotjs/src/custom2.htm)`