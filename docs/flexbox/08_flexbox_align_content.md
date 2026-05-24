# Flexbox - 对齐内容

* * *

如果 flex-container 有多行（当 flex-wrap:wrap 时），align-content 属性定义容器内每行的对齐方式。

**用法**-

```
align-content: flex-start | flex-end | center | space-between | space-around | stretch;

```

该属性接受以下值 -

*   **拉伸**- 内容中的行将拉伸以填充剩余空间。

*   **flex-start** - 内容中的所有行都打包在容器的开头。

*   **flex-end** - 内容中的所有行都包装在容器的末尾。

*   **center** - 内容中的所有行都包装在容器的中心。

*   **space- Between** - 额外的空间均匀分布在行之间。

*   **space-around** - 额外的空间均匀分布在行之间，每行周围的空间相等（包括第一行和最后一行）

## 中心

将此值传递给属性**align-content**时，所有行都被包装在容器的中心。

![Flex 对齐内容 - 中心](img/731e6c8894f3a7ba6c7aa59b51b01278.png)

**以下示例演示了将值中心**传递给**align-content**属性的结果。

[*现场演示*](http://tpcg.io/x0tMEP) *```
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
         font-size:25px;
         padding:15px;
         width:43%;
      }
      .container{
         display:flex;
         height:100vh;
         flex-wrap:wrap;
         align-content:center;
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

[/flexbox/src/align_content_center.htm](/flexbox/src/align_content_center.htm)

## 弹性启动

将此值传递给属性**align-content**时，所有行都被打包在容器的开头。

![Flex 对齐内容 - 开始](img/ccf42bd895eb430427678bdc242e6e60.png)

**以下示例演示了将值flex-start**传递给**align-content**属性的结果。

[*现场演示*](http://tpcg.io/wQzrlO) *```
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
         font-size:25px;
         padding:15px;
         width:40%;
      }
      .container{
         display:flex;
         height:100vh;
         flex-wrap:wrap;
         align-content:flex-start;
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

[/flexbox/src/align_content_start.htm](/flexbox/src/align_content_start.htm)

## 柔性端

将此值传递给属性**align-content**时，所有行都被打包在容器的末尾。

![Flex 对齐内容 - 结束](img/339d7d2897f4ae8c7071a53088146ce9.png)

**以下示例演示了将值flex-end**传递给**align-content**属性的结果。

[*现场演示*](http://tpcg.io/VYdhuJ) *```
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
         font-size:25px;
         padding:15px;
         width:40%;
      }
      .container{
         display:flex;
         height:100vh;
         flex-wrap:wrap;
         align-content:flex-end;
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

[/flexbox/src/align_content_end.htm](/flexbox/src/align_content_end.htm)

## 拉紧

将此值传递给属性**align-content**时，线条将拉伸以填充剩余空间。

![弹性对齐内容 - 拉伸](img/9a06496aa77ec27bbea15e0b5b4ea8b1.png)

以下示例演示了将值**stretch**传递给**align-content**属性的结果。

[*现场演示*](http://tpcg.io/cN74Kr) *```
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
         font-size:25px;
         padding:15px;
         width:40;
      }
      .container{
         display:flex;
         height:100vh;
         flex-wrap:wrap;
         align-content:stretch;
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

[/flexbox/src/align_content_stretch.htm](/flexbox/src/align_content_stretch.htm)

## 周围空间

将此值传递给属性**align-content**时，额外的空间将均匀分布在行之间，每行周围的空间相等（包括第一行和最后一行）。

![Flex 对齐内容 - 周围空间](img/4ad1f0935bbbc2a0b7fe872150789d8b.png)

**以下示例演示了将值space-around**传递给**align-content**属性的结果。

[*现场演示*](http://tpcg.io/3QIo2j) *```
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
         font-size:25px;
         padding:15px;
         width:40%;
      }
      .container{
         display:flex;
         height:100vh;
         flex-wrap:wrap;
         align-content:space-around;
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

[/flexbox/src/align_content_space_around.htm](/flexbox/src/align_content_space_around.htm)

## 之间的空间

将此值传递给属性**align-content**时，额外的空间将均匀分布在行之间，其中第一行将位于容器的顶部，最后一行将位于容器的底部。

![Flex 对齐内容 - 间距](img/73c9383e365c7ee781a8e3820653448a.png)

以下示例演示了将值**space- Between**传递给**align-content**属性的结果。

[*现场演示*](http://tpcg.io/9V0WC3) *```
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
         font-size:25px;
         padding:15px;
         width:40%;
      }
      .container{
         display:flex;
         height:100vh;
         flex-wrap:wrap;
         align-content:space-between;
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

[/flexbox/src/align_content_space_between.htm](/flexbox/src/align_content_space_between.htm)******