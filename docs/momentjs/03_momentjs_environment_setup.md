# MomentJS - 环境设置

* * *

在本章中，您将详细了解如何在本地计算机上设置 MomentJS 的工作环境。在开始使用 MomentJS 之前，您需要有权访问该库。您可以通过以下任何方法访问其文件 -

## 方法一：在浏览器中使用MomentJS文件

在这种方法中，我们将需要来自其官方网站的 MomentJS 文件，并将直接在浏览器中使用它。

### 步骤1

第一步，访问 MomentJS 的官方网站[https://momentjs.com](https://momentjs.com/)您将找到如下所示的主页 -

![设置](img/56144a905e9a7eb281a64f0c4637da5a.png)

请注意，有一个可用的下载选项，它为您提供最新的 MomentJS 文件。请注意，文件可以缩小或不缩小。

### 第2步

现在，将**moment.js**包含在**脚本**标记中并开始使用 MomentJS。为此，您可以使用下面给出的代码 -

```
<script type = "text/JavaScript" src = " https://MomentJS.com/downloads/moment.js"></script>

```

这里给出一个工作示例及其输出，以便更好地理解 -

### 例子

[*现场演示*](http://tpcg.io/d8Fijk) *```
<html>
   <head>
      <title>MomentJS - Working Example</title>
      <script type = "text/JavaScript" src = "https://MomentJS.com/downloads/moment.js"></script>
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
      <div style = "font-size:25px" id = "todaysdate"></div>
      <script type = "text/JavaScript">
         var a = moment().toString();
         document.getElementById("todaysdate").innerHTML = a;
      </script>
   </body>
</html>

```

### 输出

[/momentjs/src/momentjs_inside_script_tag.htm](/momentjs/src/momentjs_inside_script_tag.htm)

如上面的屏幕截图所示，还可以使用用于不同区域设置的**moment-locale**文件。现在，将文件添加到脚本标记，如下所示，并使用您选择的不同区域设置。为此，您可以使用下面给出的代码 -

```
<script type="text/JavaScript" src="https://MomentJS.com/downloads/moment-with-locales.js"></script>

```

这里给出了 moment-locale 的一个工作示例及其输出，以便更好地理解 -

[*现场演示*](http://tpcg.io/Wow88k) *```
<html>
   <head>
      <script type = "text/JavaScript" src ="https://MomentJS.com/downloads/moment-with-locales.js"></script>
   </head>
   <body>
      <h1>Moment Locale</h1>
      <div id = "datedisplay" style = "font-size:30px;"></div>
      <script type = "text/JavaScript">
         var a = moment.locale("fr");
         var c = moment().format("LLLL");
         document.getElementById("datedisplay").innerHTML = c;
      </script>
   </body>
</html>

```

### 输出

[/momentjs/src/momentjs_with_different_script_tag.htm](/momentjs/src/momentjs_with_different_script_tag.htm)

## 方法2：使用Node.js

如果您选择此方法，请确保您的系统上安装了**Node.js**和**npm**。您可以使用以下命令来安装 MomentJS -

```
npm install moment

```

MomentJS 成功安装后，您可以观察到以下输出 -

![NodeJs](img/de088fcef74d3c69ce5d91fa288c1864.png)

现在，要测试 MomentJS 是否可以与 Node.js 一起正常工作，请创建文件 test.js 并向其中添加以下代码 -

```
var moment = require('moment');
var a = moment().toString();
console.log(a);

```

现在，在命令提示符中，运行命令 node test.js，如下面的屏幕截图所示 -

![NodeJS 测试](img/14af8b7b57fedaeb8d8013e55005807b.png)

**请注意，此命令显示moment().toString()**的输出。

## 方法三：使用 Bower

Bower 是另一种获取 MomentJS 所需文件的方法。您可以使用以下命令使用 Bower 安装 MomentJS -

```
bower install --save moment

```

下面给出的屏幕截图显示了使用 Bower 安装 MomentJS -

![使用鲍尔](img/815e11cc2e1ca555d0821f8d0d0f1bb8.png)

这些是从 Bower 加载的供 MomentJS 安装的文件。安装的时刻和区域设置文件如下图所示 -

![Bower MomentJS](img/ef7e0b15db78ac8cf25306318defae72.png)**