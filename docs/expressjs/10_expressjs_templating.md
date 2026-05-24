# ExpressJS - 模板

* * *

Pug 是 Express 的模板引擎。模板引擎用于消除服务器代码与 HTML 的混乱，将字符串与现有的 HTML 模板连接起来。Pug 是一个非常强大的模板引擎，它具有多种功能，包括**过滤器、包含、继承**、插值等。这方面有很多基础知识需要涵盖。

要将 Pug 与 Express 一起使用，我们需要安装它，

```
npm install --save pug

```

现在 Pug 已安装，请将其设置为应用程序的模板引擎。您**不需要**“要求”它。将以下代码添加到您的**index.js**文件中。

```
app.set('view engine', 'pug');
app.set('views','./views');

```

现在创建一个名为views的新目录。在其中创建一个名为**first_view.pug**的文件，并在其中输入以下数据。

```
doctype html
html
   head
      title = "Hello Pug"
   body
      p.greetings#people Hello World!

```

要运行此页面，请将以下路由添加到您的应用程序 -

```
app.get('/first_template', function(req, res){
   res.render('first_view');
});

```

您将得到如下输出：**Hello World!** Pug 将这个看起来非常简单的标记转换为 html。我们不需要跟踪关闭标签，不需要使用 class 和 id 关键字，而是使用 '.' 和**“#”**来定义它们。上面的代码首先被转换为 -

```
<!DOCTYPE html>
<html>
   <head>
      <title>Hello Pug</title>
   </head>

   <body>
      <p class = "greetings" id = "people">Hello World!</p>
   </body>
</html>

```

Pug 的能力远不止简化 HTML 标记。

## 巴哥犬的重要特征

现在让我们探讨 Pug 的一些重要特征。

### 简单标签

标签根据其缩进进行嵌套。就像上面的示例一样，**<title>在****<head>**标记内缩进，因此它位于其中。但**<body>**标记位于相同的缩进位置，因此它是**<head>**标记的同级标记。

我们不需要关闭标签，一旦 Pug 遇到相同或外部缩进级别的下一个标签，它就会为我们关闭标签。

要将文本放入标签内，我们有 3 种方法 -

*   **空间分隔**

```
h1 Welcome to Pug

```

*   **管道文本**

```
div
   | To insert multiline text, 
   | You can use the pipe operator.

```

*   **文本块**

```
div.
   But that gets tedious if you have a lot of text.
   You can use "." at the end of tag to denote block of text.
   To put tags inside this block, simply enter tag in a new line and 
   indent it accordingly.

```

### 评论

**Pug 使用与JavaScript(//)**相同的语法来创建注释。这些注释被转换为 html 注释（<!--comment-->）。例如，

```
//This is a Pug comment

```

此评论将转换为以下内容。

```
<!--This is a Pug comment-->

```

### 属性

为了定义属性，我们在括号中使用逗号分隔的属性列表。类和 ID 属性具有特殊的表示形式。下面的代码行涵盖了给定 html 标签的属性、类和 id 的定义。

```
div.container.column.main#division(width = "100", height = "100")

```

这行代码被转换为以下内容。-

```
<div class = "container column main" id = "division" width = "100" height = "100"></div>
```

### 将值传递给模板

当我们渲染 Pug 模板时，我们实际上可以从路由处理程序向其传递一个值，然后我们可以在模板中使用该值。使用以下内容创建一个新的路由处理程序。

```
var express = require('express');
var app = express();

app.get('/dynamic_view', function(req, res){
   res.render('dynamic', {
      name: "TutorialsPoint", 
      url:"http://www.tutorialspoint.com"
   });
});

app.listen(3000);

```

并在views目录中创建一个新的视图文件，名为**dynamic.pug**，代码如下：

```
html
   head
      title=name
   body
      h1=name
      a(href = url) URL

```

在浏览器中打开 localhost:3000/dynamic_view；您应该得到以下输出 -

![模板中的变量](img/8393770937031bb3d9cb644eebcc21ca.png)

我们还可以在文本中使用这些传递的变量。要在标签文本之间插入传递的变量，我们使用**#{variableName}**语法。例如，在上面的示例中，如果我们想从TutorialsPoint 中添加问候语，那么我们可以执行以下操作。

```
html
   head
      title = name
   body
      h1 Greetings from #{name}
      a(href = url) URL

```

这种使用值的方法称为**插值**。上面的代码将显示以下输出。-

![模板间](img/94080f18a9c78e888437a9e51abf1af9.png)

### 条件句

我们也可以使用条件语句和循环结构。

考虑以下几点 -

如果用户已登录，页面应显示**“您好，用户”**，如果未登录，则显示**“登录/注册”**链接。为了实现这一点，我们可以定义一个简单的模板，例如 -

```
html
   head
      title Simple template
   body
      if(user)
         h1 Hi, #{user.name}
      else
         a(href = "/sign_up") Sign Up

```

当我们使用路由渲染它时，我们可以传递一个对象，如以下程序所示 -

```
res.render('/dynamic',{
   user: {name: "Ayush", age: "20"}
});

```

您将收到一条消息 -**嗨，Ayush**。但是，如果我们不传递任何对象或传递没有用户密钥的对象，那么我们将获得一个注册链接。

### 包含和组件

Pug 提供了一种非常直观的方式来创建网页组件。例如，如果您看到一个新闻网站，带有徽标和类别的标题始终是固定的。**我们可以使用包含**功能，而不是将其复制到我们创建的每个视图中。以下示例展示了我们如何使用此功能 -

使用以下代码创建 3 个视图 -

**标题.PUG**

```
div.header.
   I'm the header for this website.

```

**内容.PUG**

```
html
   head
      title Simple template
   body
      include ./header.pug
      h3 I'm the main content
      include ./footer.pug

```

**页脚.PUG**

```
div.footer.
   I'm the footer for this website.

```

为此创建一条路线，如下所示 -

```
var express = require('express');
var app = express();

app.get('/components', function(req, res){
    res.render('content');
});

app.listen(3000);
```

转到 localhost:3000/components，您将收到以下输出 -

![模板组件](img/ef800ab3c56ba1713ad7eb58d04c0c0d.png)

***include***还可用于包含纯文本、css 和 JavaScript。

帕格还有更多的功能。但这些超出了本教程的范围。[您可以在Pug](http://jade-lang.com)进一步探索 Pug 。