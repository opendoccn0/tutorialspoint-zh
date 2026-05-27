# Underscore.JS - 环境设置

在本章中，您将详细了解如何在本地计算机上设置 Underscore.JS 的工作环境。在开始使用 Underscore.JS 之前，您需要有权访问该库。您可以通过以下任何方法访问其文件 -

## 方法一：在浏览器中使用 Underscore.JS 文件

在此方法中，我们需要从其官方网站获取 Underscore.JS 文件，并将直接在浏览器中使用它。

### 步骤 1

第一步，访问 Underscore.JS 的官方网站 [https://underscorejs.org/](https://underscorejs.org/)。

请注意，有一个可用的下载选项，它为您提供最新的 `underscore-min.js` 文件 [UMD（生产）](https://underscorejs.org/underscore-min.js)。右键单击该链接并选择另存为。请注意，文件可以缩小或不缩小。

### 第 2 步

现在，将 `underscore-min.js` 包含在 `<script>` 标记内并开始使用 Underscore.JS。为此，您可以使用下面给出的代码 -

```
<script type = "text/JavaScript" src = "https://underscorejs.org/underscore-min.js"></script>
```

这里给出一个工作示例及其输出，以便更好地理解 -

### 例子

```
<html>
   <head>
      <title>Underscore.JS - Working Example</title>
      <script type = "text/JavaScript" src = "https://underscorejs.org/underscore-min.js"></script>
      <style>
         div {
            border: solid 1px #ccc;
            padding:10px;
            font-family: "Segoe UI",Arial,sans-serif;
            width: 50%;
         }
      </style>
   </head>
   <body>
      <div style = "font-size:25px" id = "list">
	  </div>
      <script type = "text/JavaScript">
         var numbers = [1, 2, 3, 4];
         var listOfNumbers = '';
         _.each(numbers, function(x) { listOfNumbers += x + ' ' });
         document.getElementById("list").innerHTML = listOfNumbers;
      </script>
   </body>
</html>
```

### 输出

[/underscorejs/src/underscorejs_inside_script_tag.htm](/underscorejs/src/underscorejs_inside_script_tag.htm)

## 方法2：使用 Node.js

如果您选择此方法，请确保您的系统上安装了 **Node.js** 和 **npm**。您可以使用以下命令来安装 Underscore.JS -

```
npm install underscore
```

成功安装 Underscore.JS 后，您可以观察到以下输出 -

```
+ 下划线@1.10.2
添加了来自 1 个贡献者的 1 个包，并在 6.331 秒内审核了 1 个包
发现0个漏洞
```

现在，要测试 Underscore.JS 是否可以与 `Node.js` 一起正常工作，请创建文件 `tester.js` 并向其中添加以下代码 -

```
var _ = require('underscore');
var numbers = [1, 2, 3, 4];
var listOfNumbers = '';
_.each(numbers, function(x) { listOfNumbers += x + ' ' });
console.log(listOfNumbers);
```

将上述程序保存在 `tester.js` 中。以下命令用于编译和执行该程序。

### 命令

```
>node tester.js
```

### 输出

```
1 2 3 4
```