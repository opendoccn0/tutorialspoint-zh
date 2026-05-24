# Framework7 - 环境

* * *

在本章中，我们将讨论如何安装和设置Framework7。

您可以通过两种方式下载 Framework7 -

从[Framework7 Github 存储库下载](https://github.com/nolimits4web/Framework7)

您可以使用 Bower 安装 Framework7，如下所示 -

```
bower install framework7

```

成功安装 Framework7 后，您需要按照以下给出的步骤在您的应用程序中使用 Framework7 -

**步骤 1** - 您需要使用以下命令安装**gulp-cli来构建 Framework7 的开发版本和发行版本。**

```
npm install gulp-cli

```

cli代表 Gulp 命令行实用程序*。*

**步骤 2** - 必须使用以下命令全局安装 Gulp。

```
npm install --global gulp

```

**步骤 3** - 接下来，安装 NodeJS 包管理器，它会安装节点程序，以便更轻松地指定和链接依赖项。以下命令用于安装 npm。

```
npm install

```

**步骤 4** - 可以使用以下命令构建 Framework7 的开发版本。

```
npm build

```

**步骤 5** - 构建 Framework7 的开发版本后，使用以下命令开始从*dist/文件夹构建应用程序。*

```
npm dist

```

**步骤 6** - 将您的应用程序文件夹保留在服务器中，并运行以下命令以在应用程序页面之间导航。

```
gulp server

```

## 从 CDN 下载 Framework7 库

CDN 或内容交付网络是旨在为用户提供文件服务的服务器网络。如果您在网页中使用 CDN 链接，则会将托管文件的责任从您自己的服务器转移到一系列外部服务器。这还有一个优点，即如果您网页的访问者已经从同一 CDN 下载了 Framework7 的副本，则无需重新下载。您可以将以下 CDN 文件包含到 HTML 文档中。

以下 CDN 用于**iOS 应用程序布局**-

```
<link rel = "stylesheet" 
   href = "https://cdnjs.cloudflare.com/ajax/libs/framework7/1.4.2/css/framework7.ios.min.css" />

```

它用于将 Framework7 iOS CSS 库包含到您的应用程序中。

```
<link rel = "stylesheet" 
   href = "https://cdnjs.cloudflare.com/ajax/libs/framework7/1.4.2/css/framework7.ios.colors.min.css" />

```

它用于将 Framework7 iOS 相关的颜色样式包含到您的应用程序中。

以下 CDN 用于**Android/Material 应用布局**-

```
<script src = "https://cdnjs.cloudflare.com/ajax/libs/framework7/1.4.2/js/framework7.min.js"></script>

```

它用于将 Framework7 JS 库包含到您的应用程序中。

```
<script src = "https://cdnjs.cloudflare.com/ajax/libs/framework7/1.4.2/css/framework7.material.min.css"></script>

```

它用于将 Framework7 Material 样式包含到您的应用程序中。

> 我们在本教程中使用该库的 CDN 版本。我们使用 AMPPS（AMPPS 是 Apache、MySQL、MongoDB、PHP、Perl 和 Python 的 WAMP、MAMP 和 LAMP 堆栈）服务器来执行我们所有的示例。

### 例子

以下示例演示了 Framework7 中简单应用程序的使用，当您单击导航栏时，该应用程序将显示带有自定义消息的警报框。

```
<!DOCTYPE html>
<html>

   <head>
      <meta name = "viewport" content = "width = device-width, initial-scale = 1, 
         maximum-scale = 1, minimum-scale = 1, user-scalable = no, minimal-ui" />
      <meta name = "apple-mobile-web-app-capable" content = "yes" />
      <meta name = "apple-mobile-web-app-status-bar-style" content = "black" />
      <title>My App</title>
      <link rel = "stylesheet" 
         href = "https://cdnjs.cloudflare.com/ajax/libs/framework7/1.4.2/css/framework7.ios.min.css" />
      <link rel = "stylesheet" 
         href = "https://cdnjs.cloudflare.com/ajax/libs/framework7/1.4.2/css/framework7.ios.colors.min.css" />
   </head>

   <body>
      //you can control the background color of the Status bar
      <div class = "statusbar-overlay"></div>
      <div class = "panel-overlay"></div>

      <div class = "panel panel-right panel-reveal">
         <div class = "content-block">
            <p>Contents goes here...</p>
         </div>
      </div>

      <div class = "views">
         <div class = "view view-main">
            <div class = "navbar">
               <div class = "navbar-inner">
                  <div class = "center sliding">My App</div>
                  <div class = "right">
                     <a href = "#" class = "link icon-only open-panel">
                        <i class = "icon icon-bars"></i>
                     </a>
                  </div>
               </div>
            </div>

            <div class = "pages navbar-through toolbar-through">
               <div data-page = "index" class = "page">
                  <div class = "page-content">
                     <p>This is simple application...</p>
                     <div class = "list-block">
                        <ul>
                           <li>
                              <a href = "envirmnt_about.html" class = "">
                                 <div class = "item-content">
                                    <div class = "item-inner">
                                       <div class = "item-title">Blog</div>
                                    </div>
                                 </div>
                              </a>
                           </li>
                        </ul>
                     </div>
                  </div>
               </div>
            </div>

            <div class = "toolbar">
               <div class = "toolbar-inner">
                  <a href = "#" class = "link">First Link</a>
                  <a href = "#" class = "link">Second Link</a>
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

            // enable the dynamic navbar for this view:
            dynamicNavbar: true
         });

         //use the 'pageInit' event handler for all pages
         $$(document).on('pageInit', function (e) {

            //get page data from event data
            var page = e.detail.page;

            if (page.name === 'blog') {

               // you will get below message in alert box when page with data-page attribute is equal to "about"
               myApp.alert('Here its your About page');
            }
         })
      </script>
   </body>

</html>

```

接下来，再创建一个 HTML 页面，即***envirmnt_about.html***，如下所示 -

**环境_about.html**

```
<div class = "navbar">
   <div class = "navbar-inner">
      <div class = "left">
         <a href = "#" class = "back link">
            <i class = "icon icon-back"></i>
            <span>Back</span>
         </a>
      </div>

      <div class = "center sliding">My Blog</div>
      <div class = "right">
         <a href = "#" class = "link icon-only open-panel">
            <i class = "icon icon-bars"></i>
         </a>
      </div>
   </div>
</div>

<div class = "pages">
   <div data-page = "blog" class = "page">
      <div class = "page-content">
         <div class = "content-block">
            <h2>My Blog</h2>
            <p>Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since the 1500s, when an unknown printer took a galley of type and scrambled it to make a type specimen book.</p>
         </div>
      </div>
   </div>
</div>

```

### 输出

让我们执行以下步骤来看看上面给出的代码是如何工作的 -

*   将上述 HTML 代码保存为服务器根文件夹中的**Framework7_environment.html文件。**

*   打开此 HTML 文件 http://localhost/framework7_environment.html 并显示输出，如下所示。

*   当您单击导航栏时，它将显示带有自定义消息的警报框。

[/framework7/src/framework7_environment.html](/framework7/src/framework7_environment.html)