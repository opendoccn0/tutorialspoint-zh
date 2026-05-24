# RIOT.JS - 循环

* * *

我们可以迭代原语或对象的 RIOT 数组，并随时创建/更新 html 元素。使用“each”结构我们可以实现它。

*   **创建数组**- 创建对象数组。

```
this.cities = [
   { city : "Shanghai" , country:"China" , done: true },
   { city : "Seoul"    , country:"South Korea" },
   { city : "Moscow"   , country:"Russia"      }
];

```

*   **添加每个属性**- 现在使用“each”属性。

```
<ul>
   <li each = { cities } ></li>
</ul> 

```

*   **迭代对象数组**- 使用对象属性迭代数组。

```
<input type = "checkbox" checked = { done }> { city } - { country }

```

## 例子

以下是完整的示例。

### 自定义7Tag.tag

```
<custom7Tag>
   <style>
      ul {
         list-style-type: none;
      }
   </style>
   <ul>
      <li each = { cities } >
         <input type = "checkbox" checked = { done }> { city } - { country }
      </li>
   </ul>
   <script>
      this.cities = [
         { city : "Shanghai" , country:"China" , done: true },
         { city : "Seoul"    , country:"South Korea" },
         { city : "Moscow"   , country:"Russia"      }
      ]; 
   </script>
</custom7Tag>

```

### 定制7.htm

```
<html>
   <head>
      <script src = "https://cdnjs.cloudflare.com/ajax/libs/riot/3.13.2/riot+compiler.min.js"></script>
   </head>
   <body>
      <custom7Tag></custom6Tag>
      <script src = "custom7Tag.tag" type = "riot/tag"></script>
      <script>
         riot.mount("custom7Tag");
      </script>
   </body>
</html>

```

这将产生以下结果 -

[/riotjs/src/custom7.htm](/riotjs/src/custom7.htm)