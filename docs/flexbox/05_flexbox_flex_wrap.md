# Flexbox - Flex-Wrap

* * *

一般来说，如果容器空间不足，其余的弹性项目将被隐藏，如下所示。

![Flex 无包裹隐藏](img/bf637050a2e933f68c50f5c755844f9a.png)

**flex-wrap**属性用于指定控制 flex-container 是单行还是多行。

**用法**-

```
flex-wrap: nowrap | wrap | wrap-reverse
flex-direction: column | column-reverse

```

该属性接受以下值 -

*   **包装**- 如果空间不足，容器的元素（弹性项目）将从上到下包装成额外的柔性线。

*   **wrap-reverse** - 如果空间不足，容器的元素（弹性项目）将从下到上包裹成额外的弹性线。

现在，我们将通过示例了解如何使用**wrap**属性。

## 裹

将值**wrap**传递给属性**flex-wrap**时，容器的元素从左到右水平排列，如下所示。

![裹](img/684545ccb76b68a387b2832da44c867f.png)

**以下示例演示了将值wrap**传递给*flex-wrap*属性的结果。*在这里，我们使用flex-direction*值**row**创建六个不同颜色的框。

[*现场演示*](http://tpcg.io/bjZfM4) *```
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
         width:100px;
      }
      .container{
         display:flex;
         border:3px solid black;
         flex-direction:row;
         flex-wrap:wrap;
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

[/flexbox/src/flex_wrap.htm](/flexbox/src/flex_wrap.htm)

## 反向换行

将值**wrapper-reverse**传递给属性**flex-wrap**时，容器的元素从左到右水平排列，如下所示。

![反向缠绕](img/6ce15e8d7c5b41d71b9ab7a03779ed0a.png)

**以下示例演示了将值wrap-reverse**传递给*flex-wrap*属性的结果。*在这里，我们使用flex-direction*值**row**创建六个不同颜色的框。

[*现场演示*](http://tpcg.io/zDLo38) *```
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
         width:100px;
      }
      .container{
         display:flex;
         border:3px solid black;
         flex-direction:row;
         flex-wrap:wrap-reverse;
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

[/flexbox/src/flex_wrap_reverse.htm](/flexbox/src/flex_wrap_reverse.htm)

## 包裹（列）

将值**wrap**传递给属性**flex-wrap**并将值**列传**递给属性**flex-direction**时，容器的元素从左到右水平排列，如下所示。

![包裹柱](img/a48082fe9413ebd206285f68da7b2f0e.png)

**以下示例演示了将值wrap**传递给**flex-wrap**属性的结果。*在这里，我们使用flex-direction*值**列**创建六个具有不同颜色的框。

[*现场演示*](http://tpcg.io/nFZ57e) *```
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
         width:100px;
      }
      .container{
         display:flex;
         border:3px solid black;
         flex-direction:column;
         flex-wrap:wrap;
         height:100vh;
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

[/flexbox/src/flex_wrap_column.htm](/flexbox/src/flex_wrap_column.htm)

## 反向换行（列）

将值**wrapp-reverse**传递给属性**flex-wrap**并将值**列传**递给属性**flex-direction**时，容器的元素从左到右水平排列，如下所示。

![换行反向列](img/afc1c06e0a2f5eef9cfb6f0b5215a32b.png)

**以下示例演示了将值wrap-reverse**传递给*flex-wrap*属性的结果。在这里，我们创建了六个具有不同颜色和*flex-direction*值**列的**框。

[*现场演示*](http://tpcg.io/jNv2zD) *```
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
         width:100px;
      }
      .container{
         display:flex;
         border:3px solid black;
         flex-direction:column;
         flex-wrap:wrap-reverse;
         height:100vh;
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

[/flexbox/src/flex_wrap_reverse_column.htm](/flexbox/src/flex_wrap_reverse_column.htm)****