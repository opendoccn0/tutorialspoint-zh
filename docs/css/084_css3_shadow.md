# CSS3 - 阴影

* * *

CSS3 支持向文本或元素添加阴影。Shadow 属性划分如下 -

*   文字阴影
*   盒子阴影

## 文字阴影

支持 CSS3 为文本添加阴影效果。以下是向文本添加阴影效果的示例 -

[*现场演示*](http://tpcg.io/7S76yu) *```
<html>
   <head>
      <style>
         h1 {
            text-shadow: 2px 2px;
         }
         h2 {
            text-shadow: 2px 2px red;
         }
         h3 {
            text-shadow: 2px 2px 5px red;
         }
         h4 {
            color: white;
            text-shadow: 2px 2px 4px #000000;
         }
         h5 {
            text-shadow: 0 0 3px #FF0000;
         }
         h6 {
            text-shadow: 0 0 3px #FF0000, 0 0 5px #0000FF;
         }
         p {
            color: white;
            text-shadow: 1px 1px 2px black, 0 0 25px blue, 0 0 5px darkblue;
         }
      </style>
   </head>

   <body>
      <h1>Tutorialspoint.com</h1>
      <h2>Tutorialspoint.com</h2>
      <h3>Tutorialspoint.com</h3>
      <h4>Tutorialspoint.com</h4>
      <h5>Tutorialspoint.com</h5>
      <h6>Tutorialspoint.com</h6>
      <p>Tutorialspoint.com</p>
   </body>
</html>

```

它将产生以下结果 -

[/css/src/css3_shadow.htm](/css/src/css3_shadow.htm)

## 盒子阴影

用于为元素添加阴影效果，以下是为元素添加阴影效果的示例。

[*现场演示*](http://tpcg.io/Uaizgc) *```
<html>
   <head>
      <style>
         div {
            width: 300px;
            height: 100px;
            padding: 15px;
            background-color: red;
            box-shadow: 10px 10px;
         }
      </style>
   </head>

   <body>
      <div>This is a div element with a box-shadow</div>
   </body>
</html>

```

它将产生以下结果 -

[/css/src/box_shadow.htm](/css/src/box_shadow.htm)**