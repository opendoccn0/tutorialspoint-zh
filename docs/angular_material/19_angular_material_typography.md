# 角度材料 - 版式

* * *

Angular Material 提供了各种排版 CSS 类，可用于在 Angular JS 应用程序中创建视觉一致性。

下表列出了不同的类及其描述。

| 先生编号 | 类名和描述 |
| 1 | **md-显示-1**以常规 34px 显示文本。 |
| 2 | **md-显示-2**以常规 45 像素显示文本。 |
| 3 | **md-显示-3**以常规 56px 显示文本。 |
| 4 | **md-显示-4**以 Light 112px 显示文本。 |
| 5 | **MD 标题**以常规 24px 显示文本。 |
| 6 | **md-标题**以中等 20 像素显示文本。 |
| 7 | **md-副标题**以常规 16px 显示文本。 |
| 8 | **md-body-1**以常规 14px 显示文本。 |
| 9 | **md-body-2**以中号 14px 显示文本。 |
| 10 | **md按钮**显示中等 14px 的按钮。 |
| 11 | **md 标题**以常规 12px 显示文本。 |

## 例子

以下示例显示了排版 CSS 类的使用。

***am_typography.htm***

[*现场演示*](https://tpcg.io/YY2IS5) *```
<html lang = "en">
   <head>
      <link rel = "stylesheet"
         href = "https://ajax.googleapis.com/ajax/libs/angular_material/1.0.0/angular-material.min.css">
      <script src = "https://ajax.googleapis.com/ajax/libs/angularjs/1.4.8/angular.min.js"></script>
      <script src = "https://ajax.googleapis.com/ajax/libs/angularjs/1.4.8/angular-animate.min.js"></script>
      <script src = "https://ajax.googleapis.com/ajax/libs/angularjs/1.4.8/angular-aria.min.js"></script>
      <script src = "https://ajax.googleapis.com/ajax/libs/angularjs/1.4.8/angular-messages.min.js"></script>
      <script src = "https://ajax.googleapis.com/ajax/libs/angular_material/1.0.0/angular-material.min.js"></script>
      <link rel = "stylesheet" href = "https://fonts.googleapis.com/icon?family=Material+Icons">

      <script language = "javascript">
         angular
            .module('firstApplication', ['ngMaterial'])
            .controller('typographyController', typographyController);

         function typographyController ($scope) {               
         }	  
      </script>      
   </head>

   <body ng-app = "firstApplication"> 
      <div class = "frameContainer" ng-controller = "typographyController as ctrl"
         layout = "column" layout-padding layout-wrap layout-fill
         style = "padding-bottom: 32px;" ng-cloak>
         <p class = "md-display-4">.md-display-4</p>
         <p class = "md-display-3">.md-display-3</p>
         <p class = "md-display-2">.md-display-2</p>
         <p class = "md-display-1">.md-display-1</p>
         <p class = "md-headline">.md-headline</p>
         <p class = "md-title">.md-title</p>
         <p class = "md-subhead">.md-subhead</p>
         <p class = "md-body-1">.md-body-1</p>
         <p class = "md-body-2">.md-body-2</p>
         <md-button>.md-button</md-button>
         <p class = "md-caption">.md-caption</p>
      </div>
   </body>
</html>

```

## 结果

验证结果。

[/angular_material/src/am_typography.htm](/angular_material/src/am_typography.htm)*