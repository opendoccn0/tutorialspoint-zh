# Flexbox - 对齐项目

* * *

**align-items**属性与**justify content**相同。但在这里，项目在交叉访问上（垂直）对齐。

**用法**-

```
align-items: flex-start | flex-end | center | baseline | stretch;

```

该属性接受以下值 -

*   **flex-start** - Flex 项目在容器顶部垂直对齐。

*   **flex-end** - 弹性项目在容器底部垂直对齐。

*   **flex-center** - 弹性项目在容器的中心垂直对齐。

*   **拉伸**- 弹性项目垂直对齐，以便它们填满容器的整个垂直空间。

*   **基线**- 弹性项目对齐，使其文本的基线沿水平线对齐。

## 弹性启动

将此值传递给属性align-items后，弹性项目在容器顶部垂直对齐。

![对齐开始](img/14a2f498b7d089372c8c6d6818c1f059.png)

**以下示例演示了将值flex-start**传递给**align-items**属性的结果。

[*现场演示*](http://tpcg.io/NvQ8od) *```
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
         height:100vh;
         align-items:flex-start;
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

[/flexbox/src/align_items_start.htm](/flexbox/src/align_items_start.htm)

## 柔性端

将此值传递给属性**align-items**后，弹性项目将在容器底部垂直对齐。

![对齐末端](img/c2d6d2dff6987fffce84b1f71ea8e920.png)

**以下示例演示了将值flex-end**传递给**align-items**属性的结果。

[*现场演示*](http://tpcg.io/NDSndC) *```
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
         height:100vh;
         align-items:flex-end;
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

[/flexbox/src/align_items_end.htm](/flexbox/src/align_items_end.htm)

## 中心

将此值传递给属性**align-items**后，弹性项目将在容器的中心垂直对齐。

![居中对齐](img/4e7bd42d620596cacacd7243cca8297a.png)

以下示例演示了将值**flex-center**传递给**align-items**属性的结果。

[*现场演示*](http://tpcg.io/HN9Aej) *```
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
         height:100vh;
         align-items:center;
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

[/flexbox/src/align_items_center.htm](/flexbox/src/align_items_center.htm)

## 拉紧

将此值传递给属性**align-items**时，弹性项目会垂直对齐，以便它们填满容器的整个垂直空间。

![对齐拉伸](img/0f454ca426ce2f278912da7cc8111bce.png)

以下示例演示了将值**stretch**传递给**align-items**属性的结果。

[*现场演示*](http://tpcg.io/cX8F8R) *```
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
         height:100vh;
         align-items:stretch;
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

[/flexbox/src/align_items_stretch.htm](/flexbox/src/align_items_stretch.htm)

## 基线

将此值传递给属性**align-items**时，Flex-items将进行对齐，使其文本的基线沿水平线对齐。

**以下示例演示了将值基线**传递给**align-items**属性的结果。

[*现场演示*](http://tpcg.io/lTMwUW) *```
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
         height:100vh;
         align-items:baseline;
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

[/flexbox/src/align_items_baseline.htm](/flexbox/src/align_items_baseline.htm)*****