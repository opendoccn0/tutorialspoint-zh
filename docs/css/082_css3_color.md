# CSS3 - 颜色

* * *

CSS3 支持的附加颜色属性如下 -

*   RGBA 颜色
*   HSL 颜色
*   HSLA 颜色
*   不透明度

**RGBA**代表**Red Green Blue Alpha**，它是CSS2的扩展，Alpha指定颜色的不透明度，参数号是0.0到1.0之间的数字。RGBA 语法示例如下所示 -

```
#d1 {background-color: rgba(255, 0, 0, 0.5);} 
#d2 {background-color: rgba(0, 255, 0, 0.5);}  
#d3 {background-color: rgba(0, 0, 255, 0.5);}

```

**HSL**代表**色调、饱和度、亮度**。这里的 Huge 是色轮上的一个程度，饱和度和亮度是 0 到 100% 之间的百分比值。HSL 的示例语法如下所示 -

```
#g1 {background-color: hsl(120, 100%, 50%);}  
#g2 {background-color: hsl(120, 100%, 75%);}  
#g3 {background-color: hsl(120, 100%, 25%);}

```

**HSLA**代表**色调、饱和度、亮度和 alpha**。Alpha 值指定不透明度，如 RGBA 所示。HSLA 的示例语法如下所示 -

```
#g1 {background-color: hsla(120, 100%, 50%, 0.3);}  
#g2 {background-color: hsla(120, 100%, 75%, 0.3);}  
#g3 {background-color: hsla(120, 100%, 25%, 0.3);}  

```

**不透明度**是较薄的涂料，需要添加黑色以增加不透明度。不透明度的示例语法如下所示 -

```
#g1 {background-color:rgb(255,0,0);opacity:0.6;}  
#g2 {background-color:rgb(0,255,0);opacity:0.6;}  
#g3 {background-color:rgb(0,0,255);opacity:0.6;} 

```

以下示例显示了 rgba 颜色属性。

[*现场演示*](http://tpcg.io/0g86Zv) *```
<html>
   <head>
      <style>
         #p1 {background-color:rgba(255,0,0,0.3);}
         #p2 {background-color:rgba(0,255,0,0.3);}
         #p3 {background-color:rgba(0,0,255,0.3);}
      </style>
   </head>

   <body>
      <p>RGBA colors:</p>
      <p id = "p1">Red</p>
      <p id = "p2">Green</p>
      <p id = "p3">Blue</p>
   </body>
</html>

```

它将产生以下结果 -

[/css/src/css3_color1.htm](/css/src/css3_color1.htm)

以下示例显示 HSL 颜色属性。

[*现场演示*](http://tpcg.io/I1h36o) *```
<html>
   <head>
      <style>
         #g1 {background-color:hsl(120, 100%, 50%);}
         #g2 {background-color:hsl(120,100%,75%);}
         #g3 {background-color:hsl(120,100%,25%);}
      </style>
   </head>

   <body>
      <p>HSL colors:</p>
      <p id = "g1">Green</p>
      <p id = "g2">Normal Green</p>
      <p id = "g3">Dark Green</p>
   </body>
</html>

```

它将产生以下结果 -

[/css/src/css3_color2.htm](/css/src/css3_color2.htm)

以下示例显示 HSLA 颜色属性。

[*现场演示*](http://tpcg.io/9zvzH4) *```
<html>
   <head>
      <style>
         #d1 {background-color:hsla(120,100%,50%,0.3);}
         #d2 {background-color:hsla(120,100%,75%,0.3);}
         #d3 {background-color:hsla(120,100%,25%,0.3);}
      </style>
   </head>

   <body>
      <p>HSLA colors:</p>
      <p id = "d1">Less opacity green</p>
      <p id = "d2">Green</p>
      <p id = "d3">Green</p>
   </body>
</html>

```

它将产生以下结果 -

[/css/src/css3_color3.htm](/css/src/css3_color3.htm)

以下示例显示了不透明度属性。

[*现场演示*](http://tpcg.io/CuCTmP) *```
<html>
   <head>
      <style>
         #m1 {background-color:rgb(255,0,0);opacity:0.6;} 
         #m2 {background-color:rgb(0,255,0);opacity:0.6;} 
         #m3 {background-color:rgb(0,0,255);opacity:0.6;}
      </style>
   </head>

   <body>
      <p>HSLA colors:</p>
      <p id = "m1">Red</p>
      <p id = "m2">Green</p>
      <p id = "m3">Blue</p>
   </body>
</html>

```

它将产生以下结果 -

[/css/src/css3_color4.htm](/css/src/css3_color4.htm)****