# CSS - 字体

* * *

本章教您如何设置 HTML 元素中可用的内容字体。您可以设置元素的以下字体属性 -

*   font **-family**属性用于更改字体的外观。

*   **font-style**属性用于使字体变为斜体或斜体。

*   font **-variant**属性用于创建小型大写字母效果。

*   font **-weight**属性用于增加或减少字体的粗细程度。

*   **font-size**属性用于增大或减小字体的大小。

*   字体属性用作指定许多其他字体属性的简写**。**

## 设置字体系列

以下示例演示了如何设置元素的字体系列。可能的值可以是任何字体系列名称。

[*现场演示*](http://tpcg.io/bodklA) *```
<html>
   <head>
   </head>

   <body>
      <p style = "font-family:georgia,garamond,serif;">
         This text is rendered in either georgia, garamond, or the 
         default serif font depending on which font  you have at your system.
      </p>
   </body>
</html>

```

这将产生以下结果 -

[/css/src/css_font1.htm](/css/src/css_font1.htm)

## 设置字体样式

以下示例演示了如何设置元素的字体样式。可能的值为*正常、斜体和倾斜*。

[*现场演示*](http://tpcg.io/5ag0Uy) *```
<html>
   <head>
   </head>

   <body>
      <p style = "font-style:italic;">
         This text will be rendered in italic style
      </p>
   </body>
</html> 

```

这将产生以下结果 -

[/css/src/css_font5.htm](/css/src/css_font5.htm)

## 设置字体变体

以下示例演示如何设置元素的字体变体。可能的值为*正常值和小型大写字母*。

[*现场演示*](http://tpcg.io/gjK7kb) *```
<html>
   <head>
   </head>

   <body>
      <p style = "font-variant:small-caps;">
         This text will be rendered as small caps
      </p>
   </body>
</html> 

```

这将产生以下结果 -

[/css/src/css_font6.htm](/css/src/css_font6.htm)

## 设置字体粗细

以下示例演示了如何设置元素的字体粗细。font-weight 属性提供指定字体粗细程度的功能。可能的值可以是*normal、bold、bolder、lighter、100、200、300、400、500、600、700、800、900*。

[*现场演示*](http://tpcg.io/HKBdoD) *```
<html>
   <head>
   </head>

   <body>
      <p style = "font-weight:bold;">
         This font is bold.
      </p>

      <p style = "font-weight:bolder;">
         This font is bolder.
      </p>

      <p style = "font-weight:500;">
         This font is 500 weight.
      </p>
   </body>
</html> 

```

这将产生以下结果 -

[/css/src/css_font7.htm](/css/src/css_font7.htm)

## 设置字体大小

以下示例演示了如何设置元素的字体大小。font-size 属性用于控制字体的大小。可能的值可以是*xx-small、x-small、small、medium、large、x-large、xx-large、更小、更大、以像素为单位或以 % 为单位的大小*。

[*现场演示*](http://tpcg.io/EBK78e) *```
<html>
   <head>
   </head>

   <body>
      <p style = "font-size:20px;">
         This font size is 20 pixels
      </p>

      <p style = "font-size:small;">
         This font size is small
      </p>

      <p style = "font-size:large;">
         This font size is large
      </p>
   </body>
</html> 

```

这将产生以下结果 -

[/css/src/css_font2.htm](/css/src/css_font2.htm)

## 设置字体大小调整

下面的例子演示了如何设置元素的字体大小调整。此属性使您能够调整 x 高度以使字体更清晰。可能的值可以是任何数字。

[*现场演示*](http://tpcg.io/YQiR1i) *```
<html>
   <head>
   </head>

   <body>
      <p style = "font-size-adjust:0.61;">
         This text is using a font-size-adjust value.
      </p>
   </body>
</html> 

```

这将产生以下结果 -

[/css/src/css_font3.htm](/css/src/css_font3.htm)

## 设置字体拉伸

以下示例演示如何设置元素的字体拉伸。此属性依赖于用户的计算机是否具有所使用字体的扩展或压缩版本。

可能的值可以是*正常、更宽、更窄、超压缩、超压缩、压缩、半压缩、半扩展、扩展、额外扩展、超扩展*。

[*现场演示*](http://tpcg.io/hknNR1) *```
<html>
   <head>
   </head>

   <body>
      <p style = "font-stretch:ultra-expanded;">
         If this doesn't appear to work, it is likely that your computer 
         doesn't have a <br>condensed or expanded version of the font being used.
      </p>
   </body>
</html> 

```

这将产生以下结果 -

[/css/src/css_font4.htm](/css/src/css_font4.htm)

## 速记属性

您可以使用*字体*属性一次设置所有字体属性。例如 -

[*现场演示*](http://tpcg.io/Rsu4Ct) *```
<html>
   <head>
   </head>

   <body>
      <p style = "font:italic small-caps bold 15px georgia;">
         Applying all the properties on the text at once.
      </p>
   </body>
</html>

```

这将产生以下结果 -

[/css/src/css_font.htm](/css/src/css_font.htm)********