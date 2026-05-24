# Ruby on Rails - 布局

* * *

布局定义 HTML 页面的周围环境。它是定义最终输出的通用外观和感觉的地方。布局文件位于 app/views/layouts 中。

该过程涉及定义布局模板，然后让控制器知道它存在并使用它。首先，让我们创建模板。

将名为 standard.html.erb 的新文件添加到 app/views/layouts 中。您可以通过文件名让控制器知道要使用什么模板，因此建议遵循相同的命名方案。

将以下代码添加到新的 standard.html.erb 文件并保存更改 -

```
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">

<html xmlns = "http://www.w3.org/1999/xhtml">

   <head>
      <meta http-equiv = "Content-Type" content = "text/html; charset = iso-8859-1" />
      <meta http-equiv = "Content-Language" content = "en-us" />
      <title>Library Info System</title>
      <%= stylesheet_link_tag "style" %>
   </head>

   <body id = "library">
      <div id = "container">

         <div id = "header">
            <h1>Library Info System</h1>
            <h3>Library powered by Ruby on Rails</h3>
         </div>

         <div id = "content">
            <%= yield -%>
         </div>

         <div id = "sidebar"></div>

      </div>
   </body>

</html>

```

除了两行之外，您刚刚添加的所有内容都是标准 HTML 元素。stylesheet_link_tag帮助器方法输出样式表 <link> **。**在本例中，我们链接 style.css 样式表。**Yield**命令让 Rails 知道它应该为此处调用的方法放置 html.erb。

现在打开**book_controller.rb**并在第一行下方添加以下行 -

```
class BookController < ApplicationController
layout 'standard'
def list
@books = Book.all
end
...................

```

它指示控制器我们要使用 standard.html.erb 文件中可用的布局。现在尝试浏览书籍，将出现以下屏幕。

![布局示例](img/44d722229c92cd3caac4f1c432afaf15.png)

## 添加样式表

到目前为止，我们还没有创建任何样式表，因此Rails 使用默认样式表。现在让我们创建一个名为 style.css 的新文件并将其保存在 /public/stylesheets 中。将以下代码添加到该文件中。

```
body {
   font-family: Helvetica, Geneva, Arial, sans-serif;
   font-size: small;
   font-color: #000;
   background-color: #fff;
}

a:link, a:active, a:visited {
   color: #CD0000;
}

input { 
   margin-bottom: 5px;
}

p { 
   line-height: 150%;
}

div#container {
   width: 760px;
   margin: 0 auto;
}

div#header {
   text-align: center;
   padding-bottom: 15px;
}

div#content {
   float: left;
   width: 450px;
   padding: 10px;
}

div#content h3 {
   margin-top: 15px;
}

ul#books {
   list-style-type: none;
}

ul#books li {
   line-height: 140%;
}

div#sidebar {
   width: 200px;
   margin-left: 480px;
}

ul#subjects {
   width: 700px;
   text-align: center;
   padding: 5px;
   background-color: #ececec;
   border: 1px solid #ccc;
   margin-bottom: 20px;
}

ul#subjects li {
   display: inline;
   padding-left: 5px;
}

```

现在刷新您的浏览器并查看差异 -

![布局示例](img/9074106f4d0f1dccacdded1281f6bad3.png)

## 下一步是什么？

下一章将介绍如何使用 Rails Scaffolding 开发应用程序，以允许用户添加、删除和修改任何数据库中的记录。