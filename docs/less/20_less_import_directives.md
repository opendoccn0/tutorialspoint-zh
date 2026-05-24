# LESS - 进口指令

* * *

### 描述

**@import**指令用于导入代码中的文件。它将 LESS 代码分布在不同的文件中，并允许轻松维护代码结构。您可以将*@import*语句放在代码中的任何位置。

例如，您可以使用**@import**关键字作为*@import "file_name.less"*导入文件。

## 文件扩展名

您可以根据不同的文件扩展名使用*@import*语句，例如 -

*   如果您使用*.css*扩展名，那么它将被视为 CSS 并且*@import*语句保持原样。

*   如果它包含任何其他扩展名，那么它将被视为 LESS 并将被导入。

*   如果没有 LESS 扩展名，那么它将作为导入的 LESS 文件附加并包含在内。

```
@import "style";      // imports the style.less
@import "style.less"; // imports the style.less
@import "style.php";  // imports the style.php as a less file
@import "style.css";  // it will kept the statement as it is

```

### 例子

以下示例演示了 SCSS 文件中变量的使用 -

```
<!doctype html>
   <head>
      <title>Import Directives</title>
      <link rel = "stylesheet" href = "style.css" type = "text/css" />
   </head>

   <body>
      <h2>Example of Import Directives</h2>
      <p class = "myline">Welcome to Tutorialspoint...</p>
   </body>
</html>

```

接下来，创建*import_dir.less*文件。

### 导入目录.less

```
.myline {
   font-size: 20px;
}

```

现在，创建*style.less*文件。

### 无风格

```
@import "http://www.tutorialspoint.com/less/import_dir.less";
.myline {
   color:#FF0000;
}

```

import_dir.less文件将从路径[https://www.tutorialspoint.com/less/import_dir.less](/less/import_dir.less)导入到*style.less文件**中*。

 *您可以使用以下命令将*style.less*编译为*style.css -*

```
lessc style.less style.css

```

执行上述命令；它将使用以下代码自动创建*style.css文件 -*

### 样式.css

```
.myline {
   font-size: 20px;
}

.myline {
   color: #FF0000;
}

```

## 输出

按照以下步骤查看上面的代码是如何工作的 -

*   将以上 html 代码保存在**import_directives.html**文件中。

*   在浏览器中打开此 HTML 文件，将显示以下输出。

![进口指令](img/746e3b04f0fb703eacea65fed6b772d1.png)*