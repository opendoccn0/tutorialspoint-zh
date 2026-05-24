# LESS - 导入

* * *

## 描述

它用于导入 LESS 或 CSS 文件的内容。

## 例子

以下示例演示了在 LESS 文件中导入的用法 -

```
<html>
   <head>
      <title>Less Importing</title>
      <link rel = "stylesheet" type = "text/css" href = "style.css" />
   </head>

   <body>
      <h1>Example using Importing</h1>
      <p class = "myclass">LESS enables customizable, 
      manageable and reusable style sheet for web site.</p>
      <p class = "myclass1">It allows reusing CSS code and 
      writing LESS code with same semantics.</p>
      <p class = "myclass2">LESS supports creating cleaner, 
      cross-browser friendly CSS faster and easier.</p>
   </body>
</html>

```

现在创建*myfile.less*文件。

### myfile.less

```
.myclass {
   color: #FF8000;
}

.myclass1 {
   color: #5882FA;
}

```

现在创建*style.less*文件。

### 无风格

```
@import "http://www.tutorialspoint.com/less/myfile.less";
.myclass2 {
   color: #FF0000;
}

```

*myfile.less*文件将从路径[https://www.tutorialspoint.com/less/myfile.less导入到](/less/myfile.less)*style.less中*

您可以使用以下命令将*style.less*文件编译为*style.css -*

```
lessc style.less style.css

```

执行上述命令；它将使用以下代码自动创建*style.css文件 -*

### 样式.css

```
.myclass {
   color: #FF8000;
}

.myclass1 {
   color: #5882FA;
}

.myclass2 {
   color: #FF0000;
}

```

## 输出

按照以下步骤查看上面的代码是如何工作的 -

*   将以上 html 代码保存在**importing.html**文件中。

*   在浏览器中打开此 HTML 文件，将显示以下输出。

![减少进口](img/94086a5dba039ddf72226b565f9e10e1.png)