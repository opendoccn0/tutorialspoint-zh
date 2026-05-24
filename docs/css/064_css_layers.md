# CSS - 层

* * *

CSS 使您有机会创建各种划分的图层。CSS 图层是指将*z-index*属性应用于彼此重叠的元素。

*z-index 属性与position*属性一起使用来创建图层效果。您可以指定哪个元素应位于顶部以及哪个元素应位于底部。

z-index 属性可以帮助您创建更复杂的网页布局。以下示例展示了如何在 CSS 中创建图层。

[*现场演示*](http://tpcg.io/sBdunr) *```
<html>
   <head>
   </head>

   <body>
      <div style = "background-color:red; 
         width:300px; 
         height:100px; 
         position:relative; 
         top:10px; 
         left:80px; 
         z-index:2">
      </div>

      <div style = "background-color:yellow; 
         width:300px; 
         height:100px; 
         position:relative; 
         top:-60px; 
         left:35px; 
         z-index:1;">
      </div>

      <div style = "background-color:green; 
         width:300px; 
         height:100px; 
         position:relative; 
         top:-220px; 
         left:120px; 
         z-index:3;">
      </div>
   </body>
</html> 

```

它将产生以下结果 -

[/css/src/layer.htm](/css/src/layer.htm)*