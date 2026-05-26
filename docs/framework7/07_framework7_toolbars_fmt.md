# Framework7 - 工具栏

## 描述

通过使用屏幕底部的导航元素，工具栏可以轻松访问其他页面。

您可以通过表中指定的两种方式使用工具栏 -

| 序列号 | 工具栏类型和说明 |
| :--- | :--- |
| 1 | [隐藏工具栏](/framework7/toolbar_hiding.htm) 通过使用加载页面的`no-toolbar`类，您可以在加载页面时自动隐藏工具栏。 |
| 2 | [底部工具栏](/framework7/toolbar_bottom.htm) 使用`toolbar-bottom`类将工具栏放置在页面底部。 |

## 工具栏方法

以下可用方法可与工具栏一起使用 -

| 序列号 | 工具栏方法及说明 |
| :--- | :--- |
| 1 | `myApp.hideToolbar(toolbar)` 它隐藏指定的工具栏。 |
| 2 | `myApp.showToolbar(toolbar)` 它显示指定的工具栏。 |
| 3 | `view.hideToolbar()` 它隐藏视图中指定的工具栏。 |
| 4 | `view.showToolbar()` 它在视图中显示指定的工具栏。 |

## 例子

下面的例子演示了Framework7中工具栏布局的使用。

首先，我们将创建一个名为`toolbar.html`的HTML页面，如下所示 -

```html
<!DOCTYPE html>
<html>

   <head>
      <meta name = "viewport" content = "width = device-width, initial-scale = 1, 
         maximum-scale = 1, minimum-scale = 1, user-scalable = no, minimal-ui" />
      <meta name = "apple-mobile-web-app-capable" content = "yes" />
      <meta name = "apple-mobile-web-app-status-bar-style" content = "black" />
      <title>Toolbar Layout</title>
      <link rel = "stylesheet" 
         href = "https://cdnjs.cloudflare.com/ajax/libs/framework7/1.4.2/css/framework7.ios.min.css" />
      <link rel = "stylesheet" 
         href = "https://cdnjs.cloudflare.com/ajax/libs/framework7/1.4.2/css/framework7.ios.colors.min.css" />
   </head>

   <body>
      <div class = "views">
         <div class = "view view-main">

            <div class = "navbar">
               <div class = "navbar-inner">
                  <div class = "center sliding">Toolbar Layout</div>
               </div>
            </div>

            <div class = "pages navbar-through">
               <div data-page = "index" class = "page with-subnavbar">
                  <div class = "page-content">
                     <p>Lorem ipsum dolor sit amet, consectetur adipiscing elit. 
                        Suspendisse at nibh felis. Nunc consequat diam et tellus tempor gravida. 
                        Donec hendrerit aliquet risus, ut tempor purus dictum sit amet. Aenean 
                        sagittis interdum leo in molestie. Aliquam sodales in diam eu consectetur. 
                        Sed posuere a orci id imperdiet.</p>

                     <p>Lorem ipsum dolor sit amet, consectetur adipiscing elit. 
                        Suspendisse at nibh felis. Nunc consequat diam et tellus tempor gravida. 
                        Donec hendrerit aliquet risus, ut tempor purus dictum sit amet. Aenean 
                        sagittis interdum leo in molestie. Aliquam sodales in diam eu consectetur. 
                        Sed posuere a orci id imperdiet.</p>
                  </div>
               </div>
            </div>

            <div class = "toolbar">
               <div class = "toolbar-inner">
                  <a href = "#" class = "link">Link 1</a>
                  <a href = "#" class = "link">Link 2</a>
                  <a href = "#" class = "link">Link 3</a>
               </div>
            </div>

         </div>
      </div>

      <script type = "text/javascript" 
         src = "https://cdnjs.cloudflare.com/ajax/libs/framework7/1.4.2/js/framework7.min.js"></script>

      <script>
         // here initialize the app
         var myApp = new Framework7();

         // If your using custom DOM library, then save it to $$ variable
         var $$ = Dom7;

         // Add the view
         var mainView = myApp.addView('.view-main', {

            // enable the dynamic navbar for this view
            dynamicNavbar: true
         });
      </script>
   </body>

</html>
```

现在，在自定义JS文件`toolbar.js`中初始化您的应用程序和视图。

## 输出

让我们执行以下步骤来看看上面给出的代码是如何工作的 -

*   将上面给定的HTML代码保存为服务器根文件夹中的`toolbar.html`文件。
*   以`http://localhost/toolbar.html`打开此HTML文件，输出如下所示。

[/framework7/src/toolbar.html](/framework7/src/toolbar.html)