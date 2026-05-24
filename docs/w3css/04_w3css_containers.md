# W3.CSS - 容器

* * *

HTML5 具有以下容器元素 -

*   **<div>** - 为 HTML 内容提供通用容器。

*   **<header>** - 表示标题部分。

*   **<footer>** - 表示页脚部分。

*   **<article>** - 代表文章。

*   **<section>** - 为各种类型的部分提供通用容器。

W3.CSS 提供**w3-container**作为主要类来设置上述所有容器的样式。W3.CSS 还具有其他类，如**w3-border**、**w3-red**、**w3-teal**、**w3-padding-32**，以向容器添加更多样式属性。

## 例子

以下示例展示了如何使用 w3-container 类来设置各种容器的样式。

### w3css_containers.htm

[*现场演示*](http://tpcg.io/wtvf4y) *```
<html>
   <head>
      <title>The W3.CSS Containers</title>
      <meta name = "viewport" content = "width = device-width, initial-scale = 1">
      <link rel = "stylesheet" href = "https://www.w3schools.com/lib/w3.css">
   </head>

   <body>
      <header class = "w3-container w3-red">
         <h1>HTML5 Tutorial</h1>
      </header>

      <div class = "w3-container w3-border w3-teal">
         <p>HTML5 is the latest and most enhanced version of HTML. Technically, HTML is not a programming language, but rather a mark up language.</p>
      </div>

      <article class = "w3-container">
         <p>The latest versions of Apple Safari, Google Chrome, Mozilla Firefox, and Opera all support many HTML5 features and Internet Explorer 9.0 will also have support for some HTML5 functionality. The mobile web browsers that come pre-installed on iPhones, iPads, and Android phones all have excellent support for HTML5.</p>
      </article>

      <section class = "w3-container">
         <p>HTML5 is designed, as much as possible, to be backward compatible with existing web browsers. New features build on existing features and allow you to provide fallback content for older browsers.</p>
      </section>

      <footer class = "w3-container w3-red">
         <p>Copyright @TutorialsPoint.COM</p>
      </footer>
   </body>
</html>

```

### 结果

验证结果。

[/w3css/src/w3css_containers.htm](/w3css/src/w3css_containers.htm)

W3.CSS 还为容器提供隐藏/关闭功能。请参阅以下示例 -

### w3css_hide_container.htm

[*现场演示*](http://tpcg.io/OHQtGf) *```
<html>
   <head>
      <title>The W3.CSS Containers</title>
      <meta name = "viewport" content="width = device-width, initial-scale = 1">
      <link rel = "stylesheet" href = "https://www.w3schools.com/lib/w3.css">
   </head>

   <body>
      <div class = "w3-container w3-border w3-teal">
         <span class = "w3-closebtn" onclick = "this.parentElement.style.display = 'none'">X</span>
         <p>Close container by clicking on the X in the upper right corner.</p>
      </div>
   </body>
</html>

```

### 结果

验证结果。

[/w3css/src/w3css_hide_container.htm](/w3css/src/w3css_hide_container.htm)**