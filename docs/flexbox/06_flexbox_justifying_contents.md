# Flexbox - 调整内容

* * *

通常，在排列弹性项目后，您可以观察到容器中剩余的额外空间，如下所示。

[/flexbox/src/justify_start.htm](/flexbox/src/justify_start.htm)

**使用justify-content**属性，您可以通过按预期分配额外空间来沿主轴对齐内容。您还可以调整弹性项目的对齐方式，以防它们溢出行。

**用法**-

```
justify-content: flex-start | flex-end | center | space-between | space-around| space-evenly;

```

该属性接受以下值 -

*   **flex-start** - 弹性项目放置在容器的开头。

*   **flex-end** - 弹性项目放置在容器的末尾。

*   **center** - 弹性项目放置在容器的中心，额外的空间均匀分布在弹性项目的开头和结尾。

*   **space- Between** - 额外的空间在弹性项目之间平均分配。

*   **space-around** - 额外的空间在弹性项目之间均匀分布，使得容器边缘及其内容之间的空间是弹性项目之间的空间的一半。

现在，我们将通过示例了解如何使用 justify-content 属性。

## 弹性启动

将此值传递给属性**justify-content**时，弹性项目将放置在容器的开头。

![调整 Flex 开始位置](img/09595267d8b88a857a177abaec0234c6.png)

**以下示例演示了将值flex-start**传递给**justify-content**属性的结果。

[*现场演示*](http://tpcg.io/7TMuKM) *```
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
         display:flex;
         border:3px solid black;
         justify-content:flex-start;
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

[/flexbox/src/justify_start.htm](/flexbox/src/justify_start.htm)

## 柔性端

将此值传递给属性**justify-content**时，弹性项目将放置在容器的末尾。

![对齐 Flex 端](img/a4758ef85d7415606951ad375d3a567e.png)

**以下示例演示了将值flex-end**传递给**justify-content**属性的结果。

[*现场演示*](http://tpcg.io/KJsoBL) *```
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
         display:flex;
         border:3px solid black;
         justify-content:flex-end;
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

[/flexbox/src/justify_end.htm](/flexbox/src/justify_end.htm)

## 中心

将此值传递给属性**justify-content**时，弹性项目将放置在容器的中心，其中额外的空间均匀分布在弹性项目的开头和结尾。

![调整 Flex 中心](img/60c3082e22b24bb9f79fe592c91c228d.png)

**以下示例演示了将值中心**传递给**justify-content**属性的结果。

[*现场演示*](http://tpcg.io/2DedkS) *```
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
         display:flex;
         border:3px solid black;
         justify-content:center;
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

[/flexbox/src/justify_center.htm](/flexbox/src/justify_center.htm)

## 之间的空间

将此值传递给属性**justify-content**时，额外的空间在 Flex 项目之间平均分配，使得任何两个 Flex 项目之间的空间相同，并且 Flex 项目的开头和结尾接触容器的边缘。

![调整 Flex 之间的间距](img/0e4398f9854a7536336bd0e372238e07.png)

**以下示例演示了将值space- Between**传递给**justify-content**属性的结果。

[*现场演示*](http://tpcg.io/nA03LH) *```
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
         display:flex;
         border:3px solid black;
         justify-content:space-between;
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

[/flexbox/src/justify_space_between.htm](/flexbox/src/justify_space_between.htm)

## 周围空间

将此值传递给属性**justify-content**时，额外的空间将在弹性项目之间平均分配，以便任何两个弹性项目之间的空间相同。但是，容器边缘与其内容（弹性项目的开始和结束）之间的空间是弹性项目之间的空间的一半。

![调整周围的弹性空间](img/47b7a8cdb7431e2b9ac73e1b47f08024.png)

**以下示例演示了将值space-around**传递给**justify-content**属性的结果。

[*现场演示*](http://tpcg.io/LJ2G04) *```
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
         display:flex;
         border:3px solid black;
         justify-content:space-around;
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

[/flexbox/src/justify_space_around.htm](/flexbox/src/justify_space_around.htm)

## 空间均匀

将此值传递给属性**justify-content**时，额外的空间将在弹性项目之间平均分配，以便任何两个弹性项目之间的空间相同（包括到边缘的空间）。

![均匀调整 Flex 空间](img/918906122237fd8becd6050643001bd8.png)

**以下示例演示了将值space-evenly**传递给**justify-content**属性的结果。

[*现场演示*](http://tpcg.io/NoWvxK) *```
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
         display:flex;
         border:3px solid black;
         justify-content:space-evenly;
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

[/flexbox/src/justify_space_evenly.htm](/flexbox/src/justify_space_evenly.htm)******