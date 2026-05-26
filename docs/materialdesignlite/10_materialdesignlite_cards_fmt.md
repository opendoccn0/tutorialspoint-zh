# Material Design Lite - 卡片

MDL 提供了一系列 CSS 类来应用各种预定义的视觉和行为增强功能并显示不同类型的卡片。下表列出了可用的类别及其效果。

| 序号 | 类名和描述 |
| :--- | :--- |
| 1 | `mdl-card` 将 `div` 元素标识为 MDL 卡容器，这是“外部” `div` 所必需的。 |
| 2 | `mdl-card--border` 将边框放置到所应用的卡片部分并在“内部” `div` 上使用。 |
| 3 | `mdl-shadow--2dp` 到 `mdl-shadow--16dp` 设置卡片的可变阴影深度（2、3、4、6、8 或 16），并且是可选的，位于“外部” `div` 上；如果省略，则不显示阴影。 |
| 4 | `mdl-card__title` 将 `div` 标识为卡片标题容器，并且在“内部”标题 `div` 上是必需的。 |
| 5 | `mdl-card__title-text` 将适当的文本特征添加到卡片标题中，并且在标题 `div` 内的头标签 (`H1` - `H6`) 上是必需的。 |
| 6 | `mdl-card__subtitle-text` 将文本特征添加到卡片副标题中，并且是可选的。它应该是 `title` 元素的子元素。 |
| 7 | `mdl-card__media` 将 `div` 标识为卡片媒体容器，并且在“内部”媒体 `div` 上是必需的。 |
| 8 | `mdl-card__supporting-text` 将 `div` 标识为卡片正文文本容器，并将适当的文本特征分配给正文文本，并且是“内部”正文文本 `div` 所必需的；文本直接进入 `div` 内部，没有中间容器。 |
| 9 | `mdl-card__actions` 将 `div` 标识为卡片操作容器，并将适当的文本特征分配给操作文本，并且是“内部”操作 `div` 所必需的；内容直接进入 `div` 内部，没有中间容器。 |

## 例子

以下示例将帮助您了解如何使用 `mdl-card` 类来显示不同类型的卡片。

### mdl_cards.htm

[现场演示](http://tpcg.io/3QO62K)

```html
<html>
   <head>
      <script 
         src = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.min.js">
      </script>

      <link rel = "stylesheet" 
         href = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.indigo-pink.min.css">
      <link rel = "stylesheet" 
         href = "https://fonts.googleapis.com/icon?family=Material+Icons"> 
      <style>
         .wide-card.mdl-card {
            width: 512px;
         }

         .square-card.mdl-card {
            width: 256px;
            height: 256px;
         }

         .image-card.mdl-card {
            width: 256px;
            height: 256px;   
            background: url('html5-mini-logo.jpg') center / cover;          
         }

         .image-card-image__filename {
            color: #000;
            font-size: 14px;
            font-weight: bold;
         }

         .event-card.mdl-card {
            width: 256px;
            height: 256px;
            background: #3E4EB8;
         }

         .event-card.mdl-card__title {
            color: #fff;
            height: 176px;
         }

         .event-card > .mdl-card__actions {
            border-color: rgba(255, 255, 255, 0.2);
            display: flex;
            box-sizing:border-box;
            align-items: center;
            color: #fff;
         }     
      </style>
   </head>

   <body>
      <table>
         <tr><td>Wide Card with Share Button</td><td>Square Card</td></tr>
         <tr>
            <td>
               <div class = "wide-card mdl-card mdl-shadow--2dp">
                  <div class = "mdl-card__title">
                     <h2 class = "mdl-card__title-text">H5</h2>
                  </div>

                  <div class = "mdl-card__supporting-text">
                     HTML5 is the next major revision of the HTML standard 
                     superseding HTML 4.01, XHTML 1.0, and XHTML 1.1. 
                     HTML5 is a standard for structuring and presenting 
                     content on the World Wide Web.
                  </div>

                  <div class = "mdl-card__actions mdl-card--border">
                     <a class = "mdl-button mdl-button--colored mdl-js-button mdl-js-ripple-effect">
                        Learn HTML5</a>
                  </div>

                  <div class = "mdl-card__menu">
                     <button class = "mdl-button mdl-button--icon mdl-js-button mdl-js-ripple-effect">
                     <i class = "material-icons">share</i></button>
                  </div>
               </div>
            </td>

            <td>
               <div class = "square-card mdl-card mdl-shadow--2dp">
                  <div class = "mdl-card__title">
                     <h2 class = "mdl-card__title-text">H5</h2>
                  </div>

                  <div class = "mdl-card__supporting-text">
                     HTML5 is the next major revision of the HTML standard 
                     superseding HTML 4.01, XHTML 1.0, and XHTML 1.1. 
                     HTML5 is a standard for structuring and presenting 
                     content on the World Wide Web.
                  </div>
                  <div class = "mdl-card__actions mdl-card--border">
                     <a class = "mdl-button mdl-button--colored mdl-js-button mdl-js-ripple-effect">
                        Learn HTML5</a>
                  </div>

                  <div class = "mdl-card__menu">
                     <button class = "mdl-button mdl-button--icon mdl-js-button mdl-js-ripple-effect">
                        <i class = "material-icons">share</i></button>
                  </div>
               </div>
            </td>
         </tr>

         <tr><td>Image Card</td><td>Event Card</td></tr>
         <tr>
            <td>
               <div class = "image-card mdl-card mdl-shadow--2dp">
                  <div class = "mdl-card__title mdl-card--expand"></div>
                  <div class = "mdl-card__actions">
                     <span class = "image-card-image__filename">html5-logo.jpg</span>
                  </div>
               </div>
            </td>

            <td>
               <div class = "event-card mdl-card mdl-shadow--2dp">
                  <div class = "mdl-card__title mdl-card--expand">
                     <h4>HTML 5 Webinar:<br/>June 14, 2016<br/>7 - 11 pm IST</h4>
                  </div>
                  <div class = "mdl-card__actions mdl-card--border">
                     <a class = "mdl-button mdl-button--colored mdl-js-button mdl-js-ripple-effect">
                        Add to Calendar</a>
                     <div class = "mdl-layout-spacer"></div>
                     <i class = "material-icons">event</i>
                  </div>
               </div>
            </td>
         </tr>          
      </table>

   </body>
</html>
```

## 结果

验证结果。

[/materialdesignlite/src/mdl_cards.htm](/materialdesignlite/src/mdl_cards.htm)