# Sass - 快速指南

## Sass - 概述

### 什么是SASS？

SASS（Syntactically Awesome Stylesheet）是一个 CSS 预处理器，有助于减少 CSS 的重复并节省时间。它是更稳定、更强大的 CSS 扩展语言，可以清晰、结构化地描述文档的风格。

它最初由`Hampton Catlin`设计，并由`Natalie Weizenbaum`于 2006 年开发。后来，`Weizenbaum`和`Chris Eppstein`使用其初始版本，通过 SassScript 扩展了 Sass。

### 为什么要使用 SASS？

*   它是一种预处理语言，为 CSS 提供缩进语法（它自己的语法）。
*   它提供了一些功能，用于创建样式表，使代码编写更高效且易于维护。
*   它是CSS的超级集，这意味着它包含CSS的所有功能，并且是一个开源预处理器，用`Ruby`编码。
*   它以比平面 CSS 更好的结构化格式提供文档样式。它使用可重用的方法、逻辑语句和一些内置函数，例如颜色操作、数学和参数列表。

### SASS的特点

*   它更稳定，更强大，并且兼容CSS版本。
*   它是 CSS 的超级集合，并且基于 JavaScript。
*   它被称为 CSS 的语法糖，这意味着它为用户提供了更轻松的方式来更清晰地阅读或表达事物。
*   它使用自己的语法并编译为可读的 CSS。
*   您可以在更短的时间内轻松地用更少的代码编写 CSS。
*   它是一个开源预处理器，被解释为CSS。

### SASS的优点

*   它允许在编程结构中编写干净的 CSS。
*   它有助于快速编写 CSS。
*   它是 CSS 的超集，可帮助设计人员和开发人员更高效、更快速地工作。
*   由于 Sass 与所有版本的 CSS 兼容，因此我们可以使用任何可用的 CSS 库。
*   可以使用嵌套语法和有用的函数，例如颜色操作、数学和其他值。

### SASS 的缺点

*   开发人员需要时间来学习该预处理器中的新功能。
*   如果很多人在同一个站点上工作，那么应该使用相同的预处理器。有些人使用Sass，有些人使用CSS直接编辑文件。因此，现场工作变得困难。
*   有可能会失去浏览器内置元素检查器的优势。

## Sass - 安装

在本章中，我们将学习安装 Ruby 的分步过程，Ruby 用于执行 SASS 文件。

### SASS 的系统要求

*   **操作系统**- 跨平台
*   **浏览器支持**- IE (Internet Explorer 8+)、Firefox、Google Chrome、Safari、Opera
*   **编程语言**- `Ruby`

### Ruby的安装

**步骤 1** - 打开链接`https://www.ruby-lang.org/en/downloads/`，您将看到如下所示的屏幕 -

![SASS安装](img/98ac654ec6bc8fb1a5ba2aa7c4465d72.png)

下载zip 文件的*当前稳定版本。*

**步骤 2** - 接下来，运行安装程序以在系统上安装`Ruby`。

**步骤 3** - 接下来，将 `Ruby` bin 文件夹添加到*PATH 用户变量*和*系统变量*以使用 gem 命令。

**路径用户变量**-

*   右键单击**我的电脑**图标。
*   选择**属性**。
*   接下来，单击**高级**选项卡，然后单击**环境变量**。

![SASS安装](img/f51e5059e6e24e60e3105386260b45c8.png)

在*“环境变量”*窗口中，双击*PATH*，如下面的屏幕截图所示 -

![SASS安装](img/4d489aff149175f7f307af312ac32400.png)

您将看到一个*编辑用户变量*框，如图所示。*在变量值*字段中添加 `ruby` bin 文件夹路径为`C:\Ruby\bin`。如果已经为其他文件设置了路径，则在其后添加分号并添加 `Ruby` 文件夹路径，如下所示。

![SASS安装](img/79a607491b51a4471ec3e9815c856d29.png)

单击**“确定”**按钮。

**系统变量**-

*   单击**新建**按钮。

![SASS安装](img/2db8c6fbdc4ea64a9888a6085493d58c.png)

接下来，将显示**新系统变量**块，如下所示。

![SASS安装](img/507a6bf307987ba9d2ad15106452e783.png)

*   在*变量名称*字段中输入`RubyOpt`，在*变量值*字段中输入`rubygems`。写入*变量名称*和*值*后，单击**“确定”**按钮。

**步骤 4** - 打开系统中的命令提示符并输入以下行 -

```
gem install sass
```

**步骤 5** - 接下来，成功安装 SASS 后您将看到以下屏幕。

![SASS安装](img/7220875c1c20356d1f9f1931094c252a.png)

### 例子

下面是一个SASS的简单例子。

```html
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

现在，我们将创建文件`style.scss`，它与 CSS 非常相似，唯一的区别是它将以 .scss 扩展名保存。.htm 和 .scss 文件都应该在`ruby`文件夹内创建。您可以将 .scss 文件保存在`ruby\lib\sass\`文件夹中（在此过程之前，在 lib 目录中创建一个名为`sass`的文件夹）。

```scss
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

当您运行上述命令时，它将自动创建`style.css`文件。每当您更改 SCSS 文件时，`style.css`文件都会自动更新。

当您运行上面给定的命令时，`style.css`文件将包含以下代码 -

#### 样式.css

```css
h1 {
   color: #AF80ED;
}
h3 {
   color: #DE5E85;
}
```

让我们执行以下步骤来看看上面给出的代码是如何工作的 -

*   将上面给出的代码保存在`hello.html`文件中。
*   在浏览器中打开此 HTML 文件。

![SASS安装](img/cced25833e423e0f34d2d888215ab52f.png)

## Sass - 语法

在本章中，我们将学习 SASS 语法。SASS 支持两种语法，即`SCSS`和**缩进语法**。

*   `SCSS`（Sassy CSS）是 CSS 语法的扩展。这意味着每个有效的 CSS 也是有效的 SCSS。SCSS 使维护大型样式表变得更加容易，并且可以识别供应商特定的语法，许多 CSS 和 SCSS 文件使用扩展名`.scss`。
*   **缩进**- 这是较旧的语法，有时简称为`SASS`。使用这种形式的语法，可以简洁地编写 CSS。SASS 文件使用扩展名`.sass`。

### SASS 缩进语法

SASS 缩进语法或简称 SASS 是基于 CSS 的 SCSS 语法的替代方案。

*   它使用*缩进*而不是**{**和**}**来分隔块。
*   为了分隔语句，它使用*换行符*而不是*分号(;)*。
*   属性声明和选择器必须放在自己*的行上，并且***{**和**}**中的语句必须放在*新行*上并*缩进*。

例如，考虑以下 SCSS 代码 -

```scss
.myclass {
   color = red;
   font-size = 0.2em;
}
```

**缩进语法**是较旧的语法，不建议在新的 Sass 文件中使用。如果您使用此文件，它将在 CSS 文件中显示错误，因为我们使用`=`而不是设置属性和变量。

使用以下命令编译上面给出的代码 -

```
sass --watch C:\ruby\lib\sass\style.scss:style.css
```

接下来，运行上面的命令；它将在`style.css`文件中显示错误，如下所示 -

```
Error: Invalid CSS after "  color = red": expected "{", was ";"
      on line 2 of C:\ruby\lib\sass\style17.scss

1:.myclass {
2:   color = red;
3:   font-size = 0.2em;
4:}
```

### SASS 的语法差异

大多数 CSS 和 SCSS 语法在 SASS 中都能完美运行。但是，存在一些差异，以下各节将对此进行解释 -

#### 属性语法

CSS 属性可以通过两种方式声明 -

*   属性的声明方式与 CSS 类似，但没有**分号(;)**。
*   **冒号(:)**将作为每个属性名称的前缀。

例如，您可以写为 -

```scss
.myclass
   :color red
   :font-size 0.2em
```

默认情况下，可以使用上述两种方式（在属性名称前面不加分号和冒号的属性声明）。但是，当您使用:property_syntax选项时，只允许指定一种属性语法。

### 多行选择器

**在缩进语法中，只要选择器出现在逗号**之后，就可以将其放置在换行符上。

#### 例子

以下示例描述了 SCSS 文件中多行选择器的使用 -

```html
<html>
   <head>
      <title>Multiline Selectors</title>
      <link rel = "stylesheet" type = "text/css" href = "style.css" />
      <link rel = "stylesheet" href = "https://maxcdn.bootstrapcdn.com/bootstrap/3.3.5/css/bootstrap.min.css">
      <script src = "https://ajax.googleapis.com/ajax/libs/jquery/2.1.3/jquery.min.js"></script>
      <script src = "https://maxcdn.bootstrapcdn.com/bootstrap/3.3.5/js/bootstrap.min.js"></script>
   </head>

   <body>
      <h2>Example using Multiline Selectors</h2 >
      <p class = "class1">Welcome to Tutorialspoint!!!</p>
      <p class = "class2">SASS stands for Syntactically Awesome Stylesheet...</p>
   </body>
</html>
```

接下来，创建文件`style.scss`。请注意`.scss`扩展名。

#### 样式.scss

```scss
.class1,
.class2{
   color:red;
}
```

您可以使用以下命令告诉 SASS 监视文件并在 SASS 文件发生更改时更新 CSS -

```
sass --watch C:\ruby\lib\sass\style.scss:style.css
```

接下来，执行上面给出的命令，它将使用以下代码自动创建`style.css`文件 -

生成的`style.css`如下所示 -

#### 样式.css

```css
.class1,
.class2 {
   color: red;
}
```

#### 输出

让我们执行以下步骤来看看上面给出的代码是如何工作的 -

*   将上面给出的 html 代码保存在`multiline_selectors.html`文件中。
*   在浏览器中打开此 HTML 文件，输出如下所示。

![Sass 语法](img/a1b8aded524897027e80e3c9a2eea419.png)

### 评论

注释占据一整行并包含嵌套在其下的所有文本。它们是基于行的缩进语法。有关评论的更多信息，请参阅此[链接](/sass/sass_comments.htm)。

### @进口

在 SASS 中，`@import`指令可以带/不带引号编写。与 SCSS 不同，它们必须与引号一起使用。

例如，在 SCSS 中，`@import`指令可以用作 -

```scss
@import "themes/blackforest";
@import "style.sass";
```

这可以在 SASS 中写为 -

```scss
@import themes/blackforest
@import fontstyle.sass
```

### 混合指令

SASS 支持`@mixin`和`@include`等指令的简写。您可以使用`=`和`+`字符来代替`@mixin`和`@include`，这需要更少的输入，并使您的代码更简单、更易于阅读。

例如，您可以将 mixin 指令编写为 -

```scss
=myclass
   font-size: 12px;
p
   +myclass
```

上面给出的代码与 -

```scss
@mixin myclass
   font-size: 12px;
p
   @include myclass
```

相同。

### 已弃用的语法

SASS 支持使用一些旧语法。但是，**不建议**在 SASS 中使用此语法。如果您使用此语法，则会显示警告，并且在后续版本中将其删除。下表显示了一些旧语法。

| S. 编号 | 运算符及描述 |
| :--- | :--- |
| 1 | `=`当将变量和属性设置为 SassScript 的值时，它被用来代替 : 。 |
| 2 | `\|\|=`每当您分配变量的默认值时，都会使用它来代替 : 。 |
| 3 | `!`而不是 `$`，`!` 被用作变量前缀。当使用它代替 `$` 时，功能不会改变。 |

## 使用 Sass

SASS通过CSS的扩展为基础语言提供了强大的支持，更加强大和稳定。您可以通过三种不同的方式使用 SASS -

*   作为命令行工具
*   作为 `Ruby` 模块
*   作为 Rack 启用框架的插件

如果您在 Windows 上使用 SASS，那么您需要先安装`Ruby`。有关安装 `Ruby` 的更多信息，请参阅[SASS 安装](/sass/sass_installation.htm)章节。

下表显示了用于执行 SASS 代码的命令 -

| S. 编号 | 命令与说明 |
| :--- | :--- |
| 1 | `sass input.scss output.css`它用于从命令行运行 SASS 代码。 |
| 2 | `sass --watch input.scss:output.css`它通知 SASS 监视该文件并在 SASS 文件发生更改时更新 CSS。 |
| 3 | `sass --watch application/sass:public/stylesheets`如果 SASS 目录中包含许多文件，则用于监视整个目录。 |

## 机架/导轨/Merb 插件

`Rack`是一个 Web 服务器接口，用于在 `Ruby` 中开发 Web 应用程序。有关 `Rack` 的信息，请访问此[链接](https://rack.github.io/)。

您可以使用`config`文件夹下的`environment.rb`文件在`Rails 3`版本中启用 `SASS`。使用以下代码为 `Rails 3` 启用 `SASS` -

```
config.gem "sass"
```

您可以在 `Rails 3`（及以上版本）的 `Gemfile` 中使用以下行，如下所示：

```
gem "sass"
```

`Rails`是一个开源 Web 框架，它使用 `JSON`、`HTML`、`CSS` 和 `JavaScript` 等 Web 标准来显示用户界面。要使用 `Rails`，您需要具备 `Ruby` 和面向对象编程的基本知识。[在此处](/ruby-on-rails/index.htm)了解有关 `Rails` 框架的更多信息。

如果您想在`Rack`应用程序中启用 `SASS`，请将以下行添加到`config.ru`文件中，该文件位于应用程序的根目录中 -

```
require 'sass/plugin/rack'
use Sass::Plugin::Rack
```

`Merb`是一个 Web 应用程序框架，为 `Rails` 提供速度和模块化。要了解有关 `Merb` 的更多信息，只需打开此[链接](https://web.archive.org/web/20081204002911/http://merbivore.com/)。

您可以通过将以下行添加到`config/dependency.rb`文件中来启用`Merb`中的 `SASS` -

```
dependency "merb-haml"
```

## 缓存

`SASS` 缓存模板和部分等文档，除非它们发生更改，否则无需解析即可重用它们。它使 `SASS` 文件的编译速度更快，并且当模板分为单独的文件并将其全部导入到一个大文件中时，效果会更好。如果删除缓存文件，下次编译时会再次生成。

## 选项

您可以使用以下行在`Rails`的`environment.rb`文件或`Rack`应用程序的`config.ru`文件中设置选项-

```
Sass::Plugin.options[:style] = :compact
```

您还可以使用以下行在 `Merb` 的`init.rb`文件中设置选项-

```
Merb::Plugin.config[:sass][:style] = :compact
```

`SASS`和`SCSS`有一些可用选项，如下表所述 -

| S. 编号 | 选项和说明 |
| :--- | :--- |
| 1 | `:style` 它显示输出的样式。 |
| 2 | `:syntax` 您可以对`sass`使用缩进语法，对`scss`使用 `CSS` 扩展语法。 |
| 3 | `:property_syntax` 它使用缩进语法来利用属性。如果不正确，则会抛出错误。例如，考虑“`background：#F5F5F5`”，其中`background`是属性名称，`#F5F5F5`是其属性值。属性名称后必须使用冒号。 |
| 4 | `:cache` 它加快了 `SASS` 文件的编译速度。默认情况下它设置为 `true`。 |
| 5 | `:read_cache` 如果未设置`cache`且设置了`read_cache`，则仅读取`SASS`文件。 |
| 6 | `:cache_store` 通过将其设置为`Sass::CacheStores::Base`的实例，它可用于存储和访问缓存结果。 |
| 7 | `:never_update` 如果模板文件发生更改，它永远不应该更新 `CSS` 文件。默认情况下它设置为 `false`。 |
| 8 | `:always_update` 每当模板文件发生更改时，它都应该更新 `CSS` 文件。 |
| 9 | `:always_check` 每当服务器启动时，它都应该检查更新。如果 `SASS` 模板文件中有更新，它将重新编译并覆盖 `CSS` 文件。 |
| 10 | `:poll` 它通过将其设置为 `true` 来使用 `Sass::Plugin::Compiler#watch` 的轮询后端（监视 `CSS` 文件的模板和更新）。 |
| 11 | `:full_exception` 每当生成的 `CSS` 文件中的 `SASS` 代码发生异常时，它都会显示错误描述。它显示发生错误的行号以及 `CSS` 文件中的源代码。 |
| 12 | `:template_location` 它提供应用程序中模板目录的路径。 |
| 13 | `:css_location` 它提供应用程序中 `CSS` 样式表的路径。 |
| 14 | `:unix_newlines` 通过将其设置为 `true`，它在写入文件时提供 `Unix` 风格的换行符。 |
| 15 | `:filename` 它是正在显示并用于报告错误的文件名的名称。 |
| 16 | `:line` 它指定 `SASS` 模板的第一行并显示错误的行号。 |
| 17 | `:load_paths` 它用于加载使用`@import`指令包含的`SASS`模板的路径。 |
| 18 | `:filesystem_importer` 它用于从使用`Sass::Importers::Base`子类处理字符串加载路径的文件系统导入文件。 |
| 19 | `:sourcemap` 它生成指示浏览器查找 `SASS` 样式的源映射。它使用三个值 - <br>- `:auto` - 它包含相对 `URI`。如果没有相对 `URI`，则使用“`file:`”`URI`。<br>- `:file` - 它使用“`file:`”`URI`，在本地工作，而不是在远程服务器上。<br>- `:inline` - 它包含源映射中的源文本，用于创建大型源映射文件。 |
| 20 | `:line_numbers` 通过将其设置为 `true`，它会显示 `CSS` 文件中报告的错误的行号。 |
| 21 | `:trace_selectors` 当它设置为 `true` 时，它有助于跟踪导入和混合的选择器。 |
| 22 | `:debug_info` 当设置为 `true` 时，它使用行号和文件提供 `SASS` 文件的调试信息。 |
| 23 | `:custom` 它使数据可供单独应用程序中的 `SASS` 函数使用。 |
| 24 | `:quiet` 它将其设置为 `true` 来禁用警告。 |

## 语法选择

您可以使用 `SASS` 命令行工具确定在 `SASS` 模板中使用哪种语法。默认情况下，`SASS` 使用[缩进语法](/sass/sass_syntax.htm)，这是基于 `CSS` 的 `SCSS` 语法的替代方案。您可以使用`scss`命令行程序，它与`sass`程序类似，但默认情况下，它认为语法是`SCSS`。

## 编码

`SASS` 通过指定以下 `CSS` 规范来使用样式表的字符编码 -

- 首先，它检查 `Unicode` 字节，然后检查`@charset`声明，然后检查 `Ruby` 字符串编码。
- 接下来，如果未设置任何内容，则它将字符集编码视为`UTF-8`。
- 使用`@charset`声明显式确定字符编码。只需在样式表的开头使用“`@charset` 编码名称”，`SASS`就会假设这是给定的字符编码。
- 如果`SASS`的输出文件包含非 `ASCII` 字符，那么它将使用`@charset`声明。

# Sass - CSS 扩展

在本章中，我们将学习**CSS 扩展**。`CSS` 扩展可用于增强网页的功能。下表列出了 `SASS` 中使用的一些 `CSS` 扩展 -

| S. 编号 | CSS 扩展和描述 |
| :--- | :--- |
| 1 | [嵌套规则](/sass/nested_rules.htm)它是一种将多个 `CSS` 规则相互组合的方法。 |
| 2 | [引用父选择器：&](/sass/parent_selectors.htm)这是使用`&`字符选择父选择器的过程。 |
| 3 | [嵌套属性](/sass/nested_properties.htm)它允许将属性嵌套到其他属性中，从而导致对另一个相关代码进行分组。 |
| 4 | [占位符选择器](/sass/placeholder_selectors.htm)`Sass`通过使用`@extend`指令支持使用类或 `id` 选择器的占位符选择器。 |

# Sass - 评论

在本章中，我们将学习 Sass **Comments**。注释是不可执行的语句，位于源代码中。注释使源代码更容易理解。`SASS` 支持两种类型的注释。

- **多行注释**- 这些注释是使用 `/*` 和 `*/` 编写的。多行注释保留在 `CSS` 输出中。
- **单行注释**- 这些注释是使用`//`后跟注释编写的。`CSS` 输出中不保留单行注释。

## 例子

以下示例演示了 `SCSS` 文件中注释的使用 -

```
<html>
   <head>
      <title>SASS comments</title>
      <link rel = "stylesheet" type = "text/css" href = "style.css"/>
   </head>

   <body>
      <h1>Welcome to TutorialsPoint</h1>
      <a href = "http://www.tutorialspoint.com/">TutorialsPoint</a>
   </body>
</html>
```

接下来，创建文件`style.scss`。

### 样式.scss

```
/* This comment is
 * more than one line long
 * since it uses the CSS comment syntax,
 * it will appear in the CSS output. */
body { color: black; }

// These comments are in single line
// They will not appear in the CSS output,
// since they use the single-line comment syntax.
a { color: blue; }
```

您可以使用以下命令告诉 `SASS` 监视文件并在 `SASS` 文件发生更改时更新 `CSS` -

```
sass --watch C:\ruby\lib\sass\style.scss:style.css
```

接下来，执行上面的命令，它将自动创建`style.css`文件，代码如下 -

### 样式.css

```
/* This comment is
 * more than one line long
 * since it uses the CSS comment syntax,
 * it will appear in the CSS output. */
body {
   color: black; }

a {
   color: blue; }
```

### 输出

让我们执行以下步骤来看看上面给出的代码是如何工作的 -

- 将上面给出的 `html` 代码保存在`sass_comments.html`文件中。
- 在浏览器中打开此 `HTML` 文件，输出如下所示。

![萨斯评论](img/a2f02ab8fd40968700b145b76fd54488.png)

要研究多行注释中的插值，请单击此[链接](/sass/sass_comments_interpolation.htm)。

## Sass – 多行注释中的插值

### 描述

多行注释中的插值在生成的 `CSS` 中得到解决。您可以在花括号内指定变量或属性名称。

### 句法

```
$var : "value";
/* multiline comments #{$var} */
```

### 例子

以下示例演示了 `SCSS` 文件中多行注释中插值的使用 -

```
<html>
   <head>
      <title>SASS comments</title>
      <link rel = "stylesheet" type = "text/css" href = "style.css"/>
   </head>

   <body>
      <h1>Welcome to TutorialsPoint</h1>
      <p>This is an example for Interpolation in SASS.</p>
   </body>
</html>
```

接下来，创建文件`style.scss`。

### 样式.scss

```
$version: "7.8";
/* Framework version for the generated CSS is #{$version}. */
```

您可以使用以下命令告诉 `SASS` 监视文件并在 `SASS` 文件发生更改时更新 `CSS` -

```
sass --watch C:\ruby\lib\sass\style.scss:style.css
```

接下来执行上面的命令；它将使用以下代码自动创建`style.css`文件

### 样式.css

```
/* Framework version for the generated CSS is 7.8\. */
```

### 输出

让我们执行以下步骤来看看上面给出的代码是如何工作的 -

- 将上面给出的 `html` 代码保存在 `sass_comments_interpolation.htm`文件中。
- 在浏览器中打开此 `HTML` 文件，输出如下所示。

![萨斯评论](img/8db0f1f9dbc37c21265da3953db7a393.png)

# Sass - 脚本

`SASS` 使用一小组称为 `SassScript` 的扩展，它可以包含在 `SASS` 文档中来根据属性值计算变量，并使用变量、算术和其他函数的属性。在使用 `mixins` 时，`SassScript` 还可以与选择器和属性名称一起使用（`Mixins` 允许在整个样式表中重复使用 `CSS` 样式）。

下表列出了 `SASS` 中使用的一些 `CSS` 扩展 -

| S. 编号 | CSS 扩展和描述 |
| :--- | :--- |
| 1 | [交互式外壳](/sass/interactive_shell.htm)它使用命令行评估 `SassScript` 表达式。 |
| 2 | [变量](/sass/variables.htm)它表示数值、字符或内存地址等数据。 |
| 3 | [数据类型](/sass/datatypes.htm)它声明每个数据对象的数据类型。 |
| 4 | [运营](/sass/operations.htm)它提供数字、颜色、字符串、布尔和列表等操作。 |
| 5 | [括号](/sass/parentheses.htm)它是一对符号，通常用圆括号（）或方括号[]分隔。 |
| 6 | [功能](/sass/functions.htm)它通过提供一些关键字参数来支持函数的使用。 |
| 7 | [插值法](/sass/interpolation.htm)它使用`#{ }`语法提供 `SassScript` 变量和属性名称。 |
| 8 | [& 在 SassScript 中](/sass/&_sassscript.htm)它允许将属性嵌套到另一个属性中，从而导致另一个相关代码组。 |
| 9 | [变量默认值](/sass/var_defaults.htm)它允许将属性嵌套到另一个属性中，从而导致另一个相关代码组。 |

# Sass - @-规则和指令

下表列出了您可以在 `SASS` 中使用的所有规则和指令。

| S. 编号 | 指令和说明 |
| :--- | :--- |
| 1 | [`@import`](/sass/directives_import.htm)它导入`SASS`或`SCSS`文件，它直接获取文件名来导入。 |
| 2 | [`@media`](/sass/directives_media.htm)它将样式规则设置为不同的媒体类型。 |
| 3 | [`@extend`](/sass/directives_extend.htm)`@extend` 指令用于共享选择器之间的规则和关系。 |
| 4 | [`@at-root`](/sass/directives_atroot.htm)`@at-root`指令是嵌套规则的集合，它能够在文档的根目录下创建样式块。 |
| 5 | [`@debug`](/sass/directives_debug.htm)`@debug` 指令检测错误并将 `SassScript` 表达式值显示到标准错误输出流。 |
| 6 | [`@warn`](/sass/directives_warn.htm)`@warn`指令用于给出有关问题的警告建议；它将 `SassScript` 表达式值显示到标准错误输出流。 |
| 7 | [`@error`](/sass/directives_error.htm)`@error` 指令将 `SassScript` 表达式值显示为致命错误。 |

# Sass - 控制指令和表达式

在本章中，我们将学习**控制指令和表达式**。基于某些条件的样式或多次应用相同的样式（但有变化）可以通过使用 `SassScript` 支持的控制指令和表达式来完成。这些控制指令是主要在 `mixins` 中使用的高级选项。它们需要相当大的灵活性，因为它们是 `Compass` 库的一部分。

下表列出了 `SASS` 中使用的控制指令和表达式 -

| S. 编号 | 控制指令和带有描述的表达式 |
| :--- | :--- |
| 1 | [如果（）](/sass/if_function.htm)根据条件，`if()`函数仅返回两种可能结果中的一个结果。 |
| 2 | [`@if`](/sass/if_directive.htm)`@if`指令接受 `SassScript` 表达式，并在表达式的结果不是`false`或`null`时使用嵌套样式。 |
| 3 | [`@for`](/sass/for_directive.htm)`@for`指令允许您在循环中生成样式。 |
| 4 | [`@each`](/sass/each_directive.htm)在`@each`指令中，定义了一个变量，其中包含列表中每个项目的值。 |
| 5 | [`@while`](/sass/while_directive.htm)它采用 `SassScript` 表达式，直到语句计算结果为 `false` 为止，它会迭代输出嵌套样式。 |

# Sass - Mixin 指令

Mixins 允许创建一组样式，这些样式可以在整个样式表中重复使用，而无需重新创建非语义类。在CSS中，mixin可以存储多个值或参数并调用函数；它有助于避免编写重复的代码。`Mixin` 名称可以互换使用下划线和连字符。以下是 Mixins 中存在的指令 -

| S. 编号 | 指令和说明 |
| --- | --- |
| 1 | [定义一个 Mixin](/sass/defining_a_mixin.htm) `@mixin` 指令用于定义 mixin。 |
| 2 | [包括 Mixin](/sass/including_a_mixin.htm) `@include` 指令用于在文档中包含 mixin。 |
| 3 | [论点](/sass/arguments.htm) SassScript 值可以作为 mixin 中的参数，当包含 mixin 时给出该值，并且可以在 mixin 中作为变量使用。 |
| 4 | [将内容块传递给 Mixin](/sass/passing_content_blocks_to_mixin.htm) 样式块被传递到 mixin。 |

# Sass - 函数指令

在本章中，我们将学习 **函数指令**。在 SASS 中，您可以创建自己的函数并在脚本上下文中使用它们，或者可以与任何值一起使用。通过使用函数名称和任意参数来调用函数。

## 例子

以下示例演示了 SCSS 文件中函数指令的使用 -

### 函数指令.htm

```html
<html>
   <head>
      <title>Nested Rules</title>
      <link rel = "stylesheet" type = "text/css" href = "style.css" />
      <link rel = "stylesheet" href = "https://maxcdn.bootstrapcdn.com/bootstrap/3.3.5/css/bootstrap.min.css">
      <script src = "https://ajax.googleapis.com/ajax/libs/jquery/2.1.3/jquery.min.js"></script>
      <script src = "https://maxcdn.bootstrapcdn.com/bootstrap/3.3.5/js/bootstrap.min.js"></script>
   </head>
   <body>
      <div class = "container" id = "set_width">
         <h2>Example for Function directives</h2>
         <p>SASS stands for Syntactically Awesome Stylesheet. </p>
      </div>
   </body>
</html>
```

接下来，创建文件 `style.scss`。

### style.scss

```scss
$first-width: 5px;
$second-width: 5px;

@function adjust_width($n) {
   @return $n * $first-width + ($n - 1) * $second-width;
}

#set_width { padding-left: adjust_width(10); }
```

您可以使用以下命令告诉 SASS 监视文件并在 SASS 文件发生更改时更新 CSS -

```bash
sass --watch C:\ruby\lib\sass\style.scss:style.css
```

接下来执行上面的命令；它将使用以下代码自动创建 `style.css` 文件 -

### style.css

```css
#set_width {
   padding-left: 95px;
}
```

### 输出

让我们执行以下步骤来看看上面给出的代码是如何工作的 -

*   将上面给出的 html 代码保存在 `function_directive.html` 文件中。
*   在浏览器中打开此 HTML 文件，输出如下所示。

![Sass 函数指令](img/2a832078d3f9bef49ed918b022f371fb.png)

在输出中，您可以看到正在应用左侧填充。

就像 mixin 一样，函数也可以访问全局定义的变量，也可以接受参数。您应该使用 `@return` 调用函数的返回值。我们可以通过使用关键字参数来调用SASS定义的函数。

调用上述函数如下所示。

```scss
#set_width { padding-left: adjust_width($n: 10); }
```

## 命名约定

为了避免命名冲突，可以为函数名称添加前缀，以便可以轻松区分它们。与 mixin 一样，用户定义的函数也支持变量参数。函数和其他 SASS 标识符可以互换使用下划线 (`_`) 和连字符 (`-`)。

例如，如果函数定义为 `adjustment_width`，则它可以用作 `adjustment-width`，反之亦然。

# Sass - 输出样式

在本章中，我们将研究 **SASS 输出样式**。SASS生成的CSS文件由默认的CSS样式组成，反映了文档的结构。默认的 CSS 样式很好，但可能并不适合所有情况；另一方面，SASS 支持许多其他样式。

它支持以下不同的输出样式 -

## ：嵌套

嵌套样式是SASS的默认样式。当您处理大型 CSS 文件时，这种样式设置方式非常有用。它使文件的结构更具可读性并且易于理解。每个属性都有自己的行，每个规则的缩进基于其嵌套深度。

例如，我们可以将代码嵌套在 SASS 文件中，如下所示 -

```scss
#first {
   background-color: #00FFFF;
   color: #C0C0C0;
}

#first p {
   width: 10em;
}

.highlight {
   text-decoration: underline;
   font-size: 5em;
   background-color: #FFFF00;
}
```

## ：扩大

在 CSS 样式的扩展类型中，每个属性和规则都有自己的行。与嵌套 CSS 样式相比，它需要更多空间。规则部分由属性组成，这些属性都在规则内，而规则不遵循任何缩进。

例如，我们可以扩展 SASS 文件中的代码，如下所示 -

```scss
#first {
   background-color: #00FFFF;
   color: #C0C0C0;
}

#first p {
   width: 10em;
}

.highlight {
   text-decoration: underline;
   font-size: 5em;
   background-color: #FFFF00;
}
```

## ：袖珍的

紧凑的 CSS 样式比 Expanded 和 Nested 占用的空间更少。它主要关注选择器而不是其属性。每个选择器占用一行，其属性也放在同一行。嵌套规则彼此相邻放置，没有换行符，单独的规则组之间将有换行符。

例如，我们可以压缩 SASS 文件中的代码，如下所示 -

```scss
#first {
   background-color: #00FFFF; color: #C0C0C0;
}

#first p {
   width: 10em;
}

.highlight {
   text-decoration: underline; font-size: 5em; background-color: #FFFF00;
}
```

## ：压缩

与上面讨论的所有其他样式相比，压缩 CSS 样式占用的空间最少。它仅在文件末尾提供空格来分隔选择器和换行符。这种样式方式令人困惑且不易阅读。

例如，我们可以压缩 SASS 文件中的代码，如下所示 -

```scss
#first {
   background-color:#00FFFF;color:#C0C0C0
}

#first p {
   width:10em
}

.highlight {
   text-decoration:underline;font-size:5em;background-color:#FFFF00
}
```

# 扩展 Sass

您可以扩展 SASS 的功能，为用户提供不同类型的功能和自定义。要使用这些功能，用户应该了解 Ruby。

## 定义自定义 SASS 函数

您可以在使用 Ruby API 时定义自己的 SASS 函数。您可以通过将自定义函数添加到 Ruby 方法来添加自定义函数，如以下代码所示 -

```ruby
module Sass::Script::Functions
   def reverse(string)
      assert_type string, :String
      Sass::Script::Value::String.new(string.value.reverse)
   end
   declare :reverse, [:string]
end
```

在代码中您可以看到，函数声明指定了函数的参数名称。如果失败，那么即使该函数正在运行并且它也接受任意关键字参数，它也不会接受任何参数。您可以使用 `value` 访问器获取 Ruby 值，并使用 `rgb`、`red`、`green` 或 `blue` 访问颜色对象。

## 缓存存储

SASS存储已解析文档的缓存，可以重复使用而无需再次解析。SASS 使用 `:cache_location` 在文件系统上写入缓存文件。它使 SASS 文件的编译速度更快，如果删除缓存文件，下次编译时将再次生成它们。您可以通过设置 `:cache_store` 选项来定义自己的缓存存储。这将在文件系统上写入缓存文件或将缓存文件共享给 ruby​​ 进程或机器。SASS 使用 `Sass::CacheStores::Base` 子类的实例来存储和检索缓存结果。

## 定制进口商

SASS 使用 `@import` 导入SCSS 和SASS 文件，并将路径传递给 `@import` 规则，为指定路径查找合适的路径代码。SASS 导入器使用文件系统加载代码并使用数据库或不同的文件命名方案添加到加载中。

单个导入器可以加载单个文件，并且可以与文件系统的路径一起放置在 `:load_paths` 数组中。使用 `@import` 时，SASS 会查找加载的路径，该路径为导入器导入路径。找到路径后，将使用导入的文件。用户可以从 `Sass::Importers::Base` 继承导入器。