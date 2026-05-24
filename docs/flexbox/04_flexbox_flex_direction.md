# Flexbox - Flex-方向

* * *

**flex-direction**属性用于指定需要放置 Flex 容器的元素（flex-items）的方向。

**用法**-

```
flex-direction: row | row-reverse | column | column-reverse

```

该属性接受四个值 -

*   **row** - 从左到右水平排列容器的元素。

*   **row-reverse** - 从右到左水平排列容器的元素。

*   **column** - 从左到右垂直排列容器的元素。

*   **column-reverse** - 从右到左垂直排列容器的元素。

**现在，我们将通过几个例子来演示方向**属性的使用。

## 排

将此值传递给**Direction**属性后，容器的元素将从左到右水平排列，如下所示。

![行方向.jpg](img/d893d836179adf05da3cb670280072bc.png)

**以下示例演示了将值行**传递给*flex-direction*属性的结果。*在这里，我们使用flex-direction*值**row**创建六个不同颜色的框。

[*现场演示*](http://tpcg.io/SWEoXy) *```
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:inline-flex;
         border:3px solid black;
         flex-direction:row;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>

```

它将产生以下结果 -

[/flexbox/src/row_flex_direction.htm](/flexbox/src/row_flex_direction.htm)

## 行反转

将此值传递给**Direction**属性后，容器的元素将从右到左水平排列，如下所示。

![行反转.jpg](img/e3be730081bf442eff08e9f8eb2e3392.png)

**以下示例演示了将值row-reverse**传递给*flex-direction*属性的结果。*在这里，我们使用flex-direction*值**row-reverse**创建六个不同颜色的盒子。

[*现场演示*](http://tpcg.io/7xdj0H) *```
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:inline-flex;
         border:3px solid black;
         flex-direction:row-reverse;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>

```

它将产生以下结果 -

[/flexbox/src/row_reverse_flex_direction.htm](/flexbox/src/row_reverse_flex_direction.htm)

## 柱子

将此值传递给**Direction**属性后，容器的元素会从上到下垂直排列，如下所示。

![列方向.jpg](img/f1066ee14b05cb725d226dacd7fbfc1d.png)

以下示例演示了将 value**列传**递给*flex-direction*属性的结果。*在这里，我们使用flex-direction*值**列**创建六个具有不同颜色的框。

[*现场演示*](http://tpcg.io/lmVUOD) *```
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:inline-flex;
         border:3px solid black;
         flex-direction:column;
      }
   </style>
   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>

```

它将产生以下结果 -

[/flexbox/src/column_flex_direction.htm](/flexbox/src/column_flex_direction.htm)

## 列反转

将此值传递给**Direction**属性后，容器的元素将从下到上垂直排列，如下所示。

![方向柱反转.jpg](img/5834a872b2f42cadbc29fec19c6d8484.png)

以下示例演示了将值**column-reverse**传递给*flex-direction*属性的结果。*在这里，我们使用flex-direction*值**column-reverse**创建六个不同颜色的框。

[*现场演示*](http://tpcg.io/b6JVbV) *```
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:inline-flex;
         border:3px solid black;
         flex-direction:column-reverse;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>

```

它将产生以下结果 -

[/flexbox/src/column_reverse_flex_direction.htm](/flexbox/src/column_reverse_flex_direction.htm)****