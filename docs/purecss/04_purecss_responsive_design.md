# Pure.CSS - 响应式设计

* * *

Pure.CSS 有几个特殊的类来创建响应式设计。

| 先生。 | 类名和描述 |
| 1 | **.pure-u-***将容器设置为占用任何设备上所需的空间。 |
| 2 | **.pure-u-sm-***设置容器在宽度 ≥ 568px 的设备上占据所需空间。 |
| 3 | **.pure-u-md-***将容器设置为在宽度 ≥ 768px 的设备上占据所需空间。 |
| 4 | **.pure-u-lg-***将容器设置为在宽度 ≥ 1024px 的设备上占据所需空间。 |
| 5 | **.pure-u-xl-***将容器设置为在宽度 ≥ 1280px 的设备上占据所需空间。 |

在下面的示例中，我们将创建一个响应式网格，其中一行有四列。列应在小屏幕上堆叠，在中型屏幕上应占据宽度：50%，在大屏幕上应占据宽度：25%。

这是通过为小屏幕添加**.pure-u-1类、为中型屏幕****添加 .pure-u-md-1-2 类**以及为大屏幕添加**.pure-u-lg-1-4来完成的。**调整页面大小以查看网格对屏幕尺寸的响应。

## 例子

purecss_responsive_design.htm

[*现场演示*](http://tpcg.io/hWXQSC) *```
<html>
   <head>
      <title>The PURE.CSS Containers</title>
      <meta name = "viewport" content = "width = device-width, initial-scale = 1">
      <link rel = "stylesheet" href = "https://yui.yahooapis.com/pure/0.6.0/pure-min.css">
      <link rel = "stylesheet" href = "https://yui.yahooapis.com/pure/0.6.0/grids-responsive-min.css">

      <style>
         .grids-example {
            background: rgb(250, 250, 250);
            margin: 2em auto;            
            font-family: Consolas, 'Liberation Mono', Courier, monospace;
            text-align: center;					
         }	

         .graybox {
            background: rgb(240, 240, 240);
            border: 1px solid #ddd;			
         }	 
      </style>
   </head>
   <body> 

      <div class = "grids-example">       	  
         <div class = "pure-g">
            <div class = "pure-u-1-1">
               <div class = "graybox">
                  <p>These four columns should stack on small screens, 
                  should take up width: 50% on medium-sized screens, and should 
                  take up width: 25% on large screens.</p>
               </div>
            </div>

            <div class = "pure-u-1 pure-u-md-1-2 pure-u-lg-1-4">
               <div class = "graybox">
                  <p>First Column</p>
               </div>
            </div>

            <div class = "pure-u-1 pure-u-md-1-2 pure-u-lg-1-4">
               <div class="graybox">
                  <p>Second Column</p>
               </div>
            </div>

            <div class = "pure-u-1 pure-u-md-1-2 pure-u-lg-1-4">
               <div class="graybox">
                  <p>Third Column</p>
               </div>
            </div>

            <div class = "pure-u-1 pure-u-md-1-2 pure-u-lg-1-4">
               <div class = "graybox">
                  <p>Fourth Column</p>
               </div>
            </div>
         </div>
      </div>

      <div class = "grids-example">
         <div class = "pure-g">
            <div class = "pure-u-1">
               <div class = "graybox">
                   <p>This column is to occupy the complete space of a row.</p>
               </div>
            </div>
         </div>
      </div>

      <div class = "grids-example">
         <div class = "pure-g">
            <div class = "pure-u-2-5">
               <div class = "graybox">
                  <p>This column is to occupy the two-fifth of the space of a row.</p>
               </div>
            </div>
         </div>
      </div>

      <div class = "grids-example">
         <div class = "pure-g">
            <div class = "pure-u-3-5">
               <div class = "graybox">
                  <p>This column is to occupy the three-fifth of the space of a row.</p>
               </div>
            </div>
         </div>
      </div>   

      <div class = "grids-example">
         <div class = "pure-g">
            <div class = "pure-u-1-3">
               <div class = "graybox">
                  <p>Column 1: This column is to occupy the one-third of the
                  space of a row on all devices.</p>
               </div>
            </div>

            <div class = "pure-u-1-3">
               <div class = "graybox">
                  <p>Column 2: This column is to occupy the one-third of the space 
                     of a row on all devices.</p>
               </div>
            </div>

            <div class = "pure-u-1-3">
               <div class = "graybox">
                  <p>Column 3: This column is to occupy the one-third of the space of a 
                     row on all devices.</p>
               </div>
            </div>
         </div>
      </div>	
   </body>
</html>

```

## 结果

验证结果。

[/purecss/src/purecss_responsive_design.htm](/purecss/src/purecss_responsive_design.htm)*