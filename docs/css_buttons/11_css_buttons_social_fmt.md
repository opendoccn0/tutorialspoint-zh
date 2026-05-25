# CSS 按钮 - 社交按钮用法

Social Buttons 库是一组纯 CSS 制作的 CSS 按钮，基于 Bootstrap 和 Font Awesome。

## 加载社交按钮

要加载 `bootstrap-social.css` 库，请从 [github](https://github.com/lipis/bootstrap-social) 下载 `bootstrap-social.css` 并将以下行粘贴到网页的 `<head>` 部分。

```html
<head>
   <link rel = "stylesheet" href = "bootstrap-social.css">
</head>
```

## 使用按钮

使用 HTML 锚标记创建一个按钮，并使用社交说明符 `btn-social` 添加样式 `btn`、`btn-block`。

[现场演示](http://tpcg.io/SK8TY2)

```html
<html>
   <head>
      <link rel = "stylesheet" href = "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.3.0/css/font-awesome.min.css">
      <link rel = "stylesheet" href = "http://maxcdn.bootstrapcdn.com/bootstrap/3.3.4/css/bootstrap.min.css">
      <link rel = "stylesheet" href = "/css_buttons/bootstrap-social.css">
   </head>

   <body>
      <a class = "btn btn-block btn-social btn-twitter">
         <span class = "fa fa-twitter"></span>
         Login with Twitter
      </a>
   </body>
</html>
```

它将产生以下输出 -

Login with Twitter

## 定义尺寸

您可以通过使用 CSS 定义按钮的大小并将其与类名称一起使用来增大或减小按钮的大小，如下所示。在给定的示例中，我们更改了四种尺寸。

[现场演示](http://tpcg.io/RAX7Em)

```html
<html>
   <head>
      <link rel = "stylesheet" href = "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.3.0/css/font-awesome.min.css">
      <link rel = "stylesheet" href = "http://maxcdn.bootstrapcdn.com/bootstrap/3.3.4/css/bootstrap.min.css">
      <link rel = "stylesheet" href = "/css_buttons/bootstrap-social.css">
   </head>

   <body>
      <a class = "btn btn-block btn-lg btn-social btn-twitter">
         <span class = "fa fa-twitter"></span>
         Login with Twitter
      </a>
      <a class = "btn btn-block btn-md btn-social btn-twitter">
         <span class = "fa fa-twitter"></span>
         Login with Twitter
      </a>
      <a class = "btn btn-block btn-sm btn-social btn-twitter">
         <span class = "fa fa-twitter"></span>
         Login with Twitter
      </a>
      <a class = "btn btn-block btn-xs btn-social btn-twitter">
         <span class = "fa fa-twitter"></span>
         Login with Twitter
      </a>
   </body>
</html>
```

它将产生以下输出 -

Login with Twitter Login with Twitter Login with Twitter Login with Twitter

## 仅使用图标

以下示例显示如何选择仅图标按钮。

```html
<html>
   <head>
      <link rel = "stylesheet" href = "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.3.0/css/font-awesome.min.css">
      <link rel = "stylesheet" href = "http://maxcdn.bootstrapcdn.com/bootstrap/3.3.4/css/bootstrap.min.css">
      <link rel = "stylesheet" href = "bootstrap-social.css">
   </head>

   <body>
      <a class = "btn btn-social-icon btn-twitter">
         <span class = "fa fa-twitter"></span>
      </a>   
   </body> 
</html>
```

它将产生以下输出 -