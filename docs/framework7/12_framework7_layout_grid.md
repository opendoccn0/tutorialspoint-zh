# Framework7 - 布局网格

* * *

## 描述

Framework7 提供了不同类型的网格类型来根据用户需要放置内容。

布局网格提供不同类型的列大小，如下表所述 -

| 序列号 | 班级 | 表类 | 宽度 |
| 1 | 第 5 栏 | 平板电脑 5 | 5% |
| 2 | 第 10 栏 | 平板电脑 10 | 10% |
| 3 | 15 号栏 | 平板电脑 15 | 15% |
| 4 | 20号栏 | 平板电脑-20 | 20% |
| 5 | 第 25 栏 | 平板电脑-25 | 25% |
| 6 | 30 号栏 | 平板电脑-30 | 30% |
| 7 | 第 33 栏 | 平板电脑 33 | 33.3% |
| 8 | 35 号栏 | 平板电脑 35 | 35% |
| 9 | 40号栏 | 平板电脑-40 | 40% |
| 10 | 45号栏 | 平板电脑-45 | 45% |
| 11 | 50号栏 | 平板电脑-50 | 50% |
| 12 | 55 号栏 | 平板电脑-55 | 55% |
| 13 | 60 号栏 | 平板电脑-60 | 60% |
| 14 | 65 号栏 | 平板电脑 65 | 65% |
| 15 | 66 号栏 | 平板电脑 66 | 66.6% |
| 16 | 70 号栏 | 平板电脑-70 | 70% |
| 17 号 | 75 号栏 | 平板电脑-75 | 75% |
| 18 | 80 号 | 平板电脑-80 | 80% |
| 19 | 85号栏 | 平板电脑-85 | 85% |
| 20 | 90号 | 平板电脑-90 | 90% |
| 21 | 95号栏 | 平板电脑 95 | 95% |
| 21 | 100 号口 | 平板电脑-100 | 100% |
| 22 | 自动列 | 平板电脑汽车 | 等宽 |

## 例子

以下示例提供了网格布局，用于根据需要在 Framework7 中放置内容 -

```
<!DOCTYPE html>
<html>

   <head>
      <meta name = "viewport" content = "width = device-width, initial-scale = 1, 
         maximum-scale = 1, minimum-scale = 1, user-scalable = no, minimal-ui" />
      <meta name = "apple-mobile-web-app-capable" content = "yes" />
      <meta name = "apple-mobile-web-app-status-bar-style" content = "black" />
      <title>Layout Grid</title>
      <link rel = "stylesheet" 
         href = "https://cdnjs.cloudflare.com/ajax/libs/framework7/1.4.2/css/framework7.ios.min.css" />
      <link rel = "stylesheet" 
         href = "https://cdnjs.cloudflare.com/ajax/libs/framework7/1.4.2/css/framework7.ios.colors.min.css" />

      <style>
         div[class* = "col-"] {
            background: #fff;
            text-align: center;
            color: #000;
            border: 1px solid #D8D8D8;
         }
         .row {
            margin-bottom: 10px;
         }
      </style>
   </head>

   <body>
      <div class = "views">
         <div class = "view view-main">

            <div class = "navbar">
               <div class = "navbar-inner">
                  <div class = "center sliding">Layout Grid</div>
               </div>
            </div>

            <div class = "pages">
               <div data-page = "index" class = "page navbar-fixed">
                  <div class = "page-content">
                     <div class = "content-block-title">Columns with gutter</div>

                     <div class = "content-block">
                        <div class = "row">
                           <div class = "col-50">col 1</div>
                           <div class = "col-50">col 2</div>
                        </div>

                        <div class = "row">
                           <div class = "col-25">col 1</div>
                           <div class = "col-25">col 2</div>
                           <div class = "col-25">col 3</div>
                           <div class = "col-25">col 4</div>
                        </div>

                        <div class = "row">
                           <div class = "col-33">col 1</div>
                           <div class = "col-33">col 2</div>
                           <div class = "col-33">col 3</div>
                        </div>

                        <div class = "content-block-title">Columns without gutter</div>

                        <div class = "content-block">
                           <div class = "row no-gutter">
                              <div class = "col-50">col 1</div>
                              <div class = "col-50">col 2</div>
                           </div>

                           <div class = "row no-gutter">
                              <div class = "col-25">col 1</div>
                              <div class = "col-25">col 2</div>
                              <div class = "col-25">col 3</div>
                              <div class = "col-25">col 4</div>
                           </div>

                           <div class = "row no-gutter">
                              <div class = "col-33">col 1</div>
                              <div class = "col-33">col 2</div>
                              <div class = "col-33">col 3</div>
                           </div>
                        </div>

                        <div class = "content-block-title">Nested Columns</div>
                        <div class = "content-block">
                           <div class = "row">

                              <div class = "col-50">
                                 col 1
                                 <div class = "row">
                                    <div class = "col-40">col 2</div>
                                    <div class = "col-60">col 3</div>
                                 </div>
                              </div>

                              <div class = "col-50">
                                 col 1
                                 <div class = "row">
                                    <div class = "col-75">col 2</div>
                                    <div class = "col-25">col 3</div>
                                 </div>
                              </div>

                           </div>
                        </div>

                        <div class = "content-block-title">Columns With Different Equal Width</div>

                        <div class = "content-block">
                           <div class = "row">
                              <div class = "col-100 tablet-50">col 1</div>
                              <div class = "col-100 tablet-50">col 2</div>
                           </div>

                           <div class = "row">
                              <div class = "col-50 tablet-25">col 1</div>
                              <div class = "col-50 tablet-25">col 2</div>
                              <div class = "col-50 tablet-25">col 3</div>
                              <div class = "col-50 tablet-25">col 4</div>
                           </div>

                           <div class = "row">
                              <div class = "col-100 tablet-40">col 1</div>
                              <div class = "col-50 tablet-60">col 2</div>
                              <div class = "col-50 tablet-60">col 3</div>
                              <div class = "col-100 tablet-40">col 4</div>
                           </div>
                        </div>

                        <div class = "content-block-title">Columns With Equal Width</div>

                        <div class = "content-block">
                           <div class = "row">
                              <div class = "col-auto">col-1</div>
                              <div class = "col-auto">col-2</div>
                              <div class = "col-auto">col-3</div>
                              <div class = "col-auto">col-4</div>
                           </div>

                           <div class = "row no-gutter">
                              <div class = "col-auto">col-1</div>
                              <div class = "col-auto">col-2</div>
                              <div class = "col-auto">col-3</div>
                              <div class = "col-auto">col-4</div>
                           </div>
                        </div>

                     </div>
                  </div>
               </div>
            </div>
         </div>
      </div>

      <script type = "text/javascript" 
         src = "https://cdnjs.cloudflare.com/ajax/libs/framework7/1.4.2/js/framework7.min.js"></script>

      <script>
         var myApp = new Framework7();
         var mainView = myApp.addView('.view-main');
      </script>
   </body>

</html>

```

## 输出

让我们执行以下步骤来看看上面给出的代码是如何工作的 -

*   将上面给定的 HTML 代码保存为服务器根文件夹中的**layout_grid.html文件。**

*   以 http://localhost/layout_grid.html 打开此 HTML 文件，输出显示如下。

*   此代码提供了不同类型的网格类型来根据用户需要放置内容。

[/framework7/src/layout_grid.html](/framework7/src/layout_grid.html)