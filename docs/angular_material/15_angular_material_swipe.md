# 角度材质 - 滑动

* * *

滑动功能适用于移动设备。以下指令用于处理滑动。

*   **md-swipe-down**，一个 Angular 指令用于指定向下滑动元素时的自定义Behave。

*   **md-swipe-left**，一个 Angular 指令用于指定向左滑动元素时的自定义Behave。

*   **md-swipe-right**，一个 Angular 指令用于指定元素向右滑动时的自定义Behave。

*   **md-swipe-up**，一个 Angular 指令用于指定向上滑动元素时的自定义Behave。

## 例子

以下示例展示了 md-swipe-* 的使用以及 swipe 组件的使用。

***am_swipes.htm***

[*现场演示*](https://tpcg.io/0oRaqp) *```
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

      <style>
         .swipeContainer .demo-swipe {
            padding: 20px 10px; 			
         }

         .swipeContainer .no-select {
            -webkit-touch-callout: none;
            -webkit-user-select: none;
            -khtml-user-select: none;
            -moz-user-select: none;
            -ms-user-select: none;
            user-select: none; 
         }
      </style>

      <script language = "javascript">
         angular
            .module('firstApplication', ['ngMaterial'])
            .controller('swipeController', swipeController);

         function swipeController ($scope) {
            $scope.onSwipeLeft = function(ev) {
               alert('Swiped Left!');
            };

            $scope.onSwipeRight = function(ev) {
               alert('Swiped Right!');
            };

            $scope.onSwipeUp = function(ev) {
               alert('Swiped Up!');
            };

            $scope.onSwipeDown = function(ev) {
               alert('Swiped Down!');
            };
         }	  
      </script>      
   </head>

   <body ng-app = "firstApplication"> 
      <md-card>
         <div id = "swipeContainer" ng-controller = "swipeController as ctrl"
            layout = "row" ng-cloak>
            <div flex>
               <div class = "demo-swipe" md-swipe-left = "onSwipeLeft()">
                  <span class = "no-select">Swipe me to the left</span>
                  <md-icon md-font-icon = "android" aria-label = "android"></md-icon>
               </div>

               <md-divider></md-divider>
               <div class = "demo-swipe" md-swipe-right = "onSwipeRight()">
                  <span class = "no-select">Swipe me to the right</span>
               </div>
            </div>

            <md-divider></md-divider>
            <div flex layout = "row">
               <div flex layout = "row" layout-align = "center center"
                  class = "demo-swipe" md-swipe-up = "onSwipeUp()">
                  <span class = "no-select">Swipe me up</span>
               </div>

               <md-divider></md-divider>
               <div flex layout = "row" layout-align = "center center"
                  class = "demo-swipe" md-swipe-down = "onSwipeDown()">
                  <span class = "no-select">Swipe me down</span>
               </div>
            </div>

         </div>
      </md-card>
   </body>
</html>

```

## 结果

验证结果。

[/angular_material/src/am_swipes.htm](/angular_material/src/am_swipes.htm)*