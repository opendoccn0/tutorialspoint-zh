# Flexbox - 自对齐

* * *

此属性类似于**align-items**，但在这里，它应用于单个弹性项目。

**用法**-

```
align-self: auto | flex-start | flex-end | center | baseline | stretch;

```

该属性接受以下值 -

*   **flex-start** - Flex 项目将在容器的顶部垂直对齐。

*   **flex-end** - Flex 项目将在容器底部垂直对齐。

*   **flex-center** - 弹性项目将在容器的中心垂直对齐。

*   **Stretch** - 弹性项目将垂直对齐，以填充容器的整个垂直空间。

*   **Baseline** - 弹性项目将在横轴的基线处对齐。

## 弹性启动

将此值传递给属性align-self后，特定的弹性项目将在容器的顶部垂直对齐。

![Flex Align 自启动](img/364454eaf2b28924bc4261b873866eec.png)

**以下示例演示了将值flex-start**传递给**align-self**属性的结果。

[*现场演示*](http://tpcg.io/bzYObw) *```
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta; align-self:start;}
      .box5{background:yellow;}
      .box6{background:pink;}
      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:flex;
         height:100vh;
         border:3px solid black;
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

[/flexbox/src/align_self_start.htm](/flexbox/src/align_self_start.htm)

## 柔性端

将此值传递给属性**align-self**时，特定的弹性项目将在容器的底部垂直对齐。

![Flex 对齐自端](img/357f29ee40b49a308b93081b25d2b95d.png)

**以下示例演示了将值flex-end**传递给**align-self**属性的结果。

[*现场演示*](http://tpcg.io/x1HNPM) *```
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta; align-self:flex-end;}
      .box5{background:yellow;}
      .box6{background:pink;}
      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:flex;
         height:100vh;
         border:3px solid black;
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

[/flexbox/src/align_self_end.htm](/flexbox/src/align_self_end.htm)

## 中心

将值**center**传递给属性**align-self**时，特定的弹性项目将在容器的中心垂直对齐。

![Flex 对齐自居中](img/883914ca8e0d88112f7cd5554d31ab3e.png)

**以下示例演示了将值中心**传递给**align-self**属性的结果。

[*现场演示*](http://tpcg.io/Ahdk9A) *```
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta; align-self:center;}
      .box5{background:yellow;}
      .box6{background:pink;}
      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:flex;
         height:100vh;
         border:3px solid black;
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

[/flexbox/src/align_self_center.htm](/flexbox/src/align_self_center.htm)

## 拉紧

将此值传递给属性**align-self**时，特定的弹性项目将垂直对齐，以便填充容器的整个垂直空间。

![Flex Align 自拉伸](img/4de9c48e2b90e874ee43de625fd9b258.png)

以下示例演示了将值stretch 传递给**align-self**属性的结果。

[*现场演示*](http://tpcg.io/yFLez9) *```
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta; align-self:stretch;}
      .box5{background:yellow;}
      .box6{background:pink;}
      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:flex;
         height:100vh;
         border:3px solid black;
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

[/flexbox/src/align_self_stretch.htm](/flexbox/src/align_self_stretch.htm)****