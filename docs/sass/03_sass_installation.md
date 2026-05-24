# Sass - 安装

* * *

在本章中，我们将学习安装 Ruby 的分步过程，Ruby 用于执行 SASS 文件。

### SASS 的系统要求

*   **操作系统**- 跨平台

*   **浏览器支持**- IE (Internet Explorer 8+)、Firefox、Google Chrome、Safari、Opera

*   **编程语言**- Ruby

## Ruby的安装

**步骤 1** - 打开链接[https://www.ruby-lang.org/en/downloads/](https://www.ruby-lang.org/en/downloads/)，您将看到如下所示的屏幕 -

![SASS安装](img/98ac654ec6bc8fb1a5ba2aa7c4465d72.png)

下载zip 文件的*当前稳定版本。*

**步骤 2** - 接下来，运行安装程序以在系统上安装**Ruby 。**

**步骤 3** - 接下来，将 Ruby bin 文件夹添加到*PATH 用户变量*和*系统变量*以使用 gem 命令。

**路径用户变量**-

*   右键单击**我的电脑**图标。

*   选择**属性**。

*   接下来，单击**高级**选项卡，然后单击**环境变量**。

![SASS安装](img/f51e5059e6e24e60e3105386260b45c8.png)

在*“环境变量”*窗口中，双击*PATH*，如下面的屏幕截图所示 -

![SASS安装](img/4d489aff149175f7f307af312ac32400.png)

您将看到一个*编辑用户变量*框，如图所示。*在变量值*字段中添加 ruby​​ bin 文件夹路径为**C:\Ruby\bin**。如果已经为其他文件设置了路径，则在其后添加分号并添加 Ruby 文件夹路径，如下所示。

![SASS安装](img/79a607491b51a4471ec3e9815c856d29.png)

单击**“确定”**按钮。

**系统变量**-

*   单击**新建**按钮。

![SASS安装](img/2db8c6fbdc4ea64a9888a6085493d58c.png)

接下来，将显示**新系统变量**块，如下所示。

![SASS安装](img/507a6bf307987ba9d2ad15106452e783.png)

*   在*变量名称*字段中输入**RubyOpt** ，在*变量值字段中输入***ruby​​gems**。写入*变量名称*和*值*后，单击**“确定”**按钮。

 *********步骤 4** - 打开系统中的命令提示符并输入以下行 -

```
gem install sass

```

**步骤 5** - 接下来，成功安装 SASS 后您将看到以下屏幕。

![SASS安装](img/7220875c1c20356d1f9f1931094c252a.png)

## 例子

下面是一个SASS的简单例子。

```
<html>
   <head>
      <title> Import example of sass</title>
      <link rel = "stylesheet" type = "text/css" href = "style.css"/>
   </head>

   <body>
      <h1>Simple Example</h1>
      <h3>Welcome to TutorialsPoint</h3>
   </body>
</html>

```

现在，我们将创建文件*style.scss*，它与 CSS 非常相似，唯一的区别是它将以 .scss 扩展名保存。.htm 和 .scss 文件都应该在**ruby**​​ 文件夹内创建。**您可以将 .scss 文件保存在ruby​​\lib\sass\**文件夹中（在此过程之前，在 lib 目录中创建一个名为**sass**的文件夹）。

```
h1{
   color: #AF80ED;
}

h3{
   color: #DE5E85;
}

```

您可以使用以下命令告诉 SASS 监视文件并在 SASS 文件发生更改时更新 CSS -

```
sass --watch C:\ruby\lib\sass\style.scss:style.css

```

![SASS安装](img/3515333ff1a4ae440bae1bea550350c3.png)

当您运行上述命令时，它将自动创建*style.css*文件。每当您更改 SCSS 文件时，*style.css*文件都会自动更新。

*当您运行上面给定的命令时， style.css*文件将包含以下代码 -

### 样式.css

```
h1 {
   color: #AF80ED;
}
h3 {
   color: #DE5E85;
}

```

让我们执行以下步骤来看看上面给出的代码是如何工作的 -

*   将上面给出的代码保存在**hello.html**文件中。

*   在浏览器中打开此 HTML 文件。

![SASS安装](img/cced25833e423e0f34d2d888215ab52f.png)*******