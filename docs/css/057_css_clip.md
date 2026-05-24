# CSS-剪辑

* * *

## 描述

Clip*属性*定义绝对定位元素的内容在该区域之外不可见的区域。

## 可能的值

*   **auto** - 剪切区域相当于定位元素的内容区域。

*   **shape** - 形状描述符。从 CSS2 开始，只有一种有效的形状：矩形（右上左下）。

## 适用于

块级和替换元素。

## DOM语法

```
object.style.clip = rect(top right bottom left);

```

## 例子

这是显示此属性效果的示例 -

[*现场演示*](http://tpcg.io/z99hJq) *```
<html>
   <head>
      <style type = "text/css">
         div {
            background: url(/images/css.gif);
            clip:rect(10px, 155px, 145px, 10px);
            border:2px solid black;
            height:100px;
            width:150px;
            position:absolute;
            top:inherit;
            left:0px;
         }
      </style>
   </head>

   <body>
      <div>Example of clipping one image using css clip property</div>
   </body>
</html> 

```

它将产生以下结果 -

[/css/src/css_clip.htm](/css/src/css_clip.htm)*