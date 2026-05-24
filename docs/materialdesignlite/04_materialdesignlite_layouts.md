# Material Design Lite - 布局

* * *

在本章中，我们将讨论 Material Design Lite 中的不同布局。HTML5 具有以下容器元素 -

*   **<div>** - 为 HTML 内容提供通用容器。

*   **<header>** - 表示标题部分。

*   **<footer>** - 表示页脚部分。

*   **<article>** - 代表文章。

*   **<section>** - 为各种类型的部分提供通用容器。

MDL 提供各种 CSS 类，以将各种预定义的视觉和Behave增强功能应用于容器。下表列出了可用的类别及其效果。

| 先生。 | 类名和描述 |
| 1 | **MDL 布局**将容器标识为 MDL 组件。外部容器元件上需要。 |
| 2 | **mdl-js-布局**将基本 MDL Behave添加到布局中。外部容器元件上需要。 |
| 3 | **MDL 布局__header**将容器标识为 MDL 组件。标题元素必需。 |
| 4 | **MDL 布局图标**用于添加应用程序图标。如果菜单图标都可见，则被菜单图标覆盖。可选的图标元素。 |
| 5 | **MDL 布局__标题行**将容器标识为 MDL 标题行。标头内容容器上必需的。 |
| 6 | **mdl-layout__标题**标识布局标题文本。布局标题容器上必需的。 |
| 7 | **MDL 布局间隔**用于对齐标题或抽屉内的元素。它会生长以填充剩余空间。通常用于将元素向右对齐。布局标题后面的 div 上可选。 |
| 8 | **MDL 导航**将容器标识为 MDL 导航组。导航元素必需。 |
| 9 | **mdl-navigation__link**将锚点标识为 MDL 导航链接。头和/或抽屉锚元件需要。 |
| 10 | **MDL布局__抽屉**将容器标识为 MDL 布局抽屉。抽屉容器元件需要。 |
| 11 | **MDL 布局__内容**将容器标识为 MDL 布局内容。主要元素必需。 |
| 12 | **mdl-layout__header--滚动**使标题随内容滚动。标题元素上可选。 |
| 13 | **mdl 布局--固定抽屉**使抽屉始终可见并在更大的屏幕中打开。在外部容器元件上可选，但在抽屉容器元件上不可选。 |
| 14 | **mdl 布局--固定标题**使标题始终可见，即使在小屏幕中也是如此。外部容器元件上可选。 |
| 15 | **mdl 布局--仅限大屏幕**在较小的屏幕上隐藏元素。在 mdl-layout 的任何后代上都是可选的。 |
| 16 | **mdl 布局--仅限小屏幕**在较大屏幕上隐藏元素。在 mdl-layout 的任何后代上都是可选的。 |
| 17 号 | **mdl-layout__header--瀑布**允许具有多个标题行的“瀑布”效果。标题元素上可选。 |
| 18 | **mdl-layout__header--透明**使标题透明并绘制在布局背景之上。标题元素上可选。 |
| 19 | **mdl-layout__header--接缝**使用没有阴影的标题。标题元素上可选。 |
| 20 | **mdl 布局__tab 栏**将容器标识为 MDL 选项卡栏。标题内的容器元素是必需的（选项卡式布局）。 |
| 21 | **mdl-layout__tab**将锚点标识为 MDL 选项卡链接。选项卡栏锚元素上必需的。 |
| 22 | **活跃**将选项卡标识为默认活动选项卡。选项卡栏锚定元素和关联的选项卡部分元素上的可选。 |
| 23 | **MDL 布局__选项卡面板**将容器标识为选项卡内容面板。选项卡部分元素必需。 |
| 24 | **mdl 布局--固定选项卡**使用固定选项卡而不是默认的可滚动选项卡。外部容器元素上可选，而不是标头内的容器。 |

以下示例展示了如何使用 mdl-layout 类来设置各种容器的样式。

## 固定抽屉

要创建具有固定抽屉但没有标题的模板，请使用以下 MDL 类。

*   **mdl-layout** - 将 div 标识为 MDL 组件。

*   **mdl-js-layout** - 将基本的 MDL Behave添加到外部 div。

*   **mdl-layout--fixed-drawer** - 使抽屉始终可见并在较大的屏幕中打开。

*   **mdl-layout__drawer** - 将 div 标识为 MDL 布局抽屉。

*   **mdl-layout-title** - 标识布局标题文本。

*   **mdl-navigation** - 将 div 标识为 MDL 导航组。

*   **mdl-navigation__link** - 将锚点标识为 MDL 导航链接。

*   **mdl-layout__content** - 将 div 标识为 MDL 布局内容。

### mdl_fixeddrawer.htm

[*现场演示*](http://tpcg.io/UizzAY) *```
<html>
   <head>
      <link rel = "stylesheet" 
         href = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.indigo-pink.min.css">
      <script src = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.min.js">
      </script>
      <link rel = "stylesheet" 
         href = "https://fonts.googleapis.com/icon?family=Material+Icons">
   </head>

   <body>
      <!--  No header, and the drawer stays open on larger screens (fixed drawer).-->
      <div class = "mdl-layout mdl-js-layout mdl-layout--fixed-drawer">
         <div class = "mdl-layout__drawer">
            <span class = "mdl-layout-title">HTML5 Tutorial</span>
            <nav class = "mdl-navigation">
               <a class = "mdl-navigation__link" href = "">Home</a>
               <a class = "mdl-navigation__link" href = "">About</a>    
            </nav>
         </div>

         <main class = "mdl-layout__content">
            <div class = "page-content" style = "padding-left:100px;">Hello World!</div>
         </main>
      </div>

   </body>
</html>

```

### 结果

验证结果。

[/materialdesignlite/src/mdl_fixeddrawer.htm](/materialdesignlite/src/mdl_fixeddrawer.htm)

## 固定标头

要创建具有固定标头的模板，请使用以下附加 MDL 类。

*   **mdl-layout--fixed-header** - 使标题始终可见，即使在小屏幕中也是如此。

### mdl_fixedheader.htm

[*现场演示*](http://tpcg.io/tDB45u) *```
<html>
   <head>
      <link rel = "stylesheet" 
         href = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.indigo-pink.min.css">
      <script src = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.min.js">
      </script>
      <link rel = "stylesheet" 
         href = "https://fonts.googleapis.com/icon?family=Material+Icons">
   </head>

   <body>
      <!-- Always shows a header, even in smaller screens. -->
      <div class = "mdl-layout mdl-js-layout mdl-layout--fixed-header">
         <header class = "mdl-layout__header">
            <div class = "mdl-layout__header-row">
               <!-- Title -->
               <span class = "mdl-layout-title">HTML5 Tutorial</span>
               <!-- Add spacer, to align navigation to the right -->
               <div class = "mdl-layout-spacer"></div>
               <!-- Navigation -->
               <nav class = "mdl-navigation">
                  <a class = "mdl-navigation__link" href = "" 
                     style = "color:gray">Home</a>
                  <a class = "mdl-navigation__link" href = "" 
                     style = "color:gray">About</a>
               </nav>
            </div>
         </header>

         <div class = "mdl-layout__drawer">
            <span class = "mdl-layout-title">HTML5 Tutorial</span>
            <nav class = "mdl-navigation">
               <a class = "mdl-navigation__link" href = "">Home</a>
               <a class = "mdl-navigation__link" href = "">About</a>    
            </nav>
         </div>

         <main class = "mdl-layout__content">
            <div class = "page-content">Hello World!</div>
         </main>
      </div>

   </body>
</html>

```

### 结果

验证结果。

[/materialdesignlite/src/mdl_fixedheader.htm](/materialdesignlite/src/mdl_fixedheader.htm)

## 固定头和抽屉

要创建具有固定标题和固定抽屉的模板，需要使用以下附加 MDL 类。

*   **mdl-layout--fixed-drawer** - 使抽屉始终可见并在较大的屏幕中打开。

*   **mdl-layout--fixed-header** - 使标题始终可见，即使在小屏幕中也是如此。

### mdl_fixedheader.htm

[*现场演示*](http://tpcg.io/qnXg6Z) *```
<html>
   <head>
      <link rel = "stylesheet" 
         href = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.indigo-pink.min.css">
      <script src = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.min.js">
      </script>
      <link rel = "stylesheet" 
         href = "https://fonts.googleapis.com/icon?family=Material+Icons">
   </head>

   <body>
      <!-- The drawer is always open in large screens. The header is always 
         shown, even in small screens. -->
      <div class = "mdl-layout mdl-js-layout mdl-layout--fixed-drawer mdl-layout--fixed-header">
         <header class = "mdl-layout__header">
            <div class = "mdl-layout__header-row">
               <!-- Title -->
               <span class = "mdl-layout-title">HTML5 Tutorial</span>
               <!-- Add spacer, to align navigation to the right -->
               <div class = "mdl-layout-spacer"></div>
               <!-- Navigation -->
               <nav class = "mdl-navigation">
                  <a class = "mdl-navigation__link" href = "" 
                     style = "color:gray">Home</a>
                  <a class = "mdl-navigation__link" href = "" 
                     style = "color:gray">About</a>
               </nav>
            </div>
         </header>

         <div class = "mdl-layout__drawer">
            <span class = "mdl-layout-title">HTML5 Tutorial</span>
            <nav class = "mdl-navigation">
               <a class = "mdl-navigation__link" href = "">Home</a>
               <a class = "mdl-navigation__link" href = "">About</a>    
            </nav>
         </div>

         <main class = "mdl-layout__content">
            <div class = "page-content">Hello World!</div>
         </main>
      </div>

   </body>
</html>

```

### 结果

验证结果。

[/materialdesignlite/src/mdl_fixedheader.htm](/materialdesignlite/src/mdl_fixedheader.htm)

## 滚动标题

要创建带有滚动标题的模板，需要使用以下 MDL 类。

*   **mdl-layout--header--scroll** - 使标题随内容滚动。

### mdl_scrollingheader.htm

[*现场演示*](http://tpcg.io/OAzN1b) *```
<html>
   <head>
      <link rel = "stylesheet" 
         href = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.indigo-pink.min.css">
      <script src = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.min.js">
      </script>
      <link rel = "stylesheet" 
         href = "https://fonts.googleapis.com/icon?family=Material+Icons">
   </head>

   <body>
      <!--  Uses a header that scrolls with the text, rather than 
         staying locked at the top -->
      <div class = "mdl-layout mdl-js-layout ">
         <header class = "mdl-layout__header mdl-layout__header--scroll">      
            <div class = "mdl-layout__header-row">
               <!-- Title -->
               <span class = "mdl-layout-title">HTML5 Tutorial</span>
               <!-- Add spacer, to align navigation to the right -->
               <div class = "mdl-layout-spacer"></div>
               <!-- Navigation -->
               <nav class = "mdl-navigation">
                  <a class = "mdl-navigation__link" href = "">Home</a>
                  <a class = "mdl-navigation__link" href = "">About</a>      
               </nav>
            </div>
         </header>

         <div class = "mdl-layout__drawer">
            <span class = "mdl-layout-title">HTML5 Tutorial</span>
            <nav class = "mdl-navigation">
               <a class = "mdl-navigation__link" href = "">Home</a>
               <a class = "mdl-navigation__link" href = "">About</a>    
            </nav>
         </div>

         <main class = "mdl-layout__content">
            <div class = "page-content" style = "padding-left:100px;">Hello World!
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
            </div>
         </main>
      </div>

   </body>
</html>

```

### 结果

验证结果。

[/materialdesignlite/src/mdl_scrollingheader.htm](/materialdesignlite/src/mdl_scrollingheader.htm)

## 承包头

要创建一个标题随着页面向下滚动而收缩的模板，请使用以下 MDL 类。

*   **mdl-layout__header--waterfall** - 允许具有多个标题行的“瀑布”效果。

### mdl_waterfallheader.htm

[*现场演示*](http://tpcg.io/zh3jAu) *```
<html>
   <head>
      <link rel = "stylesheet" 
         href = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.indigo-pink.min.css">
      <script src = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.min.js">
      </script>
      <link rel = "stylesheet" 
         href = "https://fonts.googleapis.com/icon?family=Material+Icons">
   </head>

   <body>
      <!-- The drawer is always open in large screens. The header is always 
         shown, even in small screens. -->
      <div class = "mdl-layout mdl-js-layout ">
         <header class = "mdl-layout__header mdl-layout__header--waterfall">
            <!-- Top row, always visible -->
            <div class = "mdl-layout__header-row">
               <!-- Title -->
               <span class = "mdl-layout-title">HTML5 Tutorial</span>
               <!-- Add spacer, to align navigation to the right -->
               <div class = "mdl-layout-spacer"></div>
            </div>

            <!-- Bottom row, not visible on scroll -->
            <div class = "mdl-layout__header-row">
               <div class = "mdl-layout-spacer"></div>
               <!-- Navigation -->
               <nav class = "mdl-navigation">
                  <a class = "mdl-navigation__link" href = "">Home</a>
                  <a class = "mdl-navigation__link" href = "">About</a>      
               </nav>
            </div>
         </header>

         <div class = "mdl-layout__drawer">
            <span class = "mdl-layout-title">HTML5 Tutorial</span>
            <nav class = "mdl-navigation">
               <a class = "mdl-navigation__link" href = "">Home</a>
               <a class = "mdl-navigation__link" href = "">About</a>    
            </nav>
         </div>

         <main class = "mdl-layout__content">
            <div class = "page-content" style = "padding-left:100px;">Hello World!
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
               <br/><br/><br/><br/><br/><br/><br/><br/>...
            </div>
         </main>
      </div>

   </body>
</html>

```

### 结果

验证结果。

[/materialdesignlite/src/mdl_waterfallheader.htm](/materialdesignlite/src/mdl_waterfallheader.htm)

## 带有可滚动选项卡的固定标题

要创建带有可滚动选项卡的标题的模板，请使用以下 MDL 类。

*   **mdl-layout__tab-bar** - 将容器标识为 MDL 选项卡栏。

*   **mdl-layout__tab** - 将锚点标识为 MDL 选项卡链接。

*   **mdl-layout__tab-panel** - 将容器标识为选项卡内容面板。

### mdl_scrollabletabheader.htm

[*现场演示*](http://tpcg.io/bKpLsI) *```
<html>
   <head>
      <link rel = "stylesheet" 
         href = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.indigo-pink.min.css">
      <script src = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.min.js">
      </script>
      <link rel = "stylesheet" 
         href = "https://fonts.googleapis.com/icon?family=Material+Icons">
   </head>

   <body>
      <!-- The drawer is always open in large screens. The header is always 
         shown, even in small screens. -->
      <div class = "mdl-layout mdl-js-layout mdl-layout--fixed-header">
         <header class = "mdl-layout__header">
            <!-- Top row, always visible -->
            <div class = "mdl-layout__header-row">
               <!-- Title -->
               <span class = "mdl-layout-title">HTML5 Tutorial</span>          
            </div>

            <!-- Tabs -->
            <div class = "mdl-layout__tab-bar mdl-js-ripple-effect">
               <a href = "#scroll-tab-1" class = "mdl-layout__tab is-active">Tab 1</a>
               <a href = "#scroll-tab-2" class = "mdl-layout__tab">Tab 2</a>
               <a href = "#scroll-tab-3" class = "mdl-layout__tab">Tab 3</a>     
            </div>
         </header>

         <div class = "mdl-layout__drawer">
            <span class = "mdl-layout-title">HTML5 Tutorial</span>
            <nav class = "mdl-navigation">
               <a class = "mdl-navigation__link" href = "">Home</a>
               <a class = "mdl-navigation__link" href = "">About</a>    
            </nav>
         </div>

         <main class = "mdl-layout__content">
            <section class = "mdl-layout__tab-panel is-active" id = "scroll-tab-1">
               <div class = "page-content">Tab 1 Contents</div>
            </section>
            <section class = "mdl-layout__tab-panel" id = "scroll-tab-2">
               <div class = "page-content">Tab 2 Contents</div>
            </section>
            <section class = "mdl-layout__tab-panel" id = "scroll-tab-3">
               <div class = "page-content">Tab 3 Contents</div>
            </section>
         </main>
      </div>

   </body>
</html>

```

### 结果

验证结果。

[/materialdesignlite/src/mdl_scrollabletabheader.htm](/materialdesignlite/src/mdl_scrollabletabheader.htm)

## 带有固定选项卡的固定标题

要创建带有固定选项卡的标题的模板，需要使用以下附加 MDL 类。

*   **mdl-layout--fixed-tabs** - 使用固定选项卡而不是默认的可滚动选项卡。

### mdl_fixedtabheader.htm

[*现场演示*](http://tpcg.io/byavgE) *```
<html>
   <head>
      <link rel = "stylesheet" 
         href = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.indigo-pink.min.css">
      <script src = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.min.js">
      </script>
      <link rel = "stylesheet" 
         href = "https://fonts.googleapis.com/icon?family=Material+Icons">
   </head>

   <body>
      <!-- The drawer is always open in large screens. The header is always 
         shown, even in small screens. -->
      <div class = "mdl-layout mdl-js-layout mdl-layout--fixed-header mdl-layout--fixed-tabs">
         <header class = "mdl-layout__header">
            <!-- Top row, always visible -->
            <div class = "mdl-layout__header-row">
               <!-- Title -->
               <span class = "mdl-layout-title">HTML5 Tutorial</span>          
            </div>

            <!-- Tabs -->
            <div class = "mdl-layout__tab-bar mdl-js-ripple-effect">
               <a href = "#scroll-tab-1" class = "mdl-layout__tab is-active">Tab 1</a>
               <a href = "#scroll-tab-2" class = "mdl-layout__tab">Tab 2</a>
               <a href = "#scroll-tab-3" class = "mdl-layout__tab">Tab 3</a>     
            </div>
         </header>

         <div class = "mdl-layout__drawer">
            <span class = "mdl-layout-title">HTML5 Tutorial</span>
            <nav class = "mdl-navigation">
               <a class = "mdl-navigation__link" href = "">Home</a>
               <a class = "mdl-navigation__link" href = "">About</a>    
            </nav>
         </div>

         <main class = "mdl-layout__content">
            <section class = "mdl-layout__tab-panel is-active" id = "scroll-tab-1">
               <div class = "page-content">Tab 1 Contents</div>
            </section>
            <section class = "mdl-layout__tab-panel" id = "scroll-tab-2">
               <div class = "page-content">Tab 2 Contents</div>
            </section>
            <section class = "mdl-layout__tab-panel" id = "scroll-tab-3">
               <div class = "page-content">Tab 3 Contents</div>
            </section>
         </main>
      </div>

   </body>
</html>

```

### 结果

验证结果。

[/materialdesignlite/src/mdl_fixedtabheader.htm](/materialdesignlite/src/mdl_fixedtabheader.htm)*******