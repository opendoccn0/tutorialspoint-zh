# 移动 Angular UI - 触摸事件

要使用触摸及其事件，您需要添加以下模块 -
```
mobile-angular-ui.gestures
```
如果您只对触摸模块感兴趣，那么您可以仅添加`mobile-angular-ui.gestures.touch`。

`$touch`是触摸模块提供的一项服务。它适用于您想要使用的任何输入设备。它提供了运动、持续时间、速度、方向等详细信息。

## `$touch`中的方法

以下是`$touch`中可用的方法 -

### `bind()`

让我们看一下`bind()`方法。

**句法**
```
$touch.bind(element, eventHandlers, [options])
```

**参数**

`element` - 您想要处理触摸细节的html元素。

`eventHandlers` - 具有特定触摸事件处理程序的对象。可用的事件处理程序是 -
- `start` - 这是`touchstart`事件的回调。
- `end` - 这是`touchend`的回调事件。
- `move` - 这是`touchmove`事件的回调。
- `cancel` - 这是`touchcancel`事件的回调。

`options` - 它是一个可以包含以下详细信息的对象 -
- `moveThreshold` - 一个整数值。开始触发`touchmove`处理程序之前移动的像素数。
- `valid` - 它是一个返回布尔值的函数，该值决定是否应处理或忽略触摸。
- `sensitiveArea` - 它可以是函数、元素或`BoundingClientRect`。敏感区域定义了边界，以便在外部有移动时释放触摸。
- `pointerTypes` - 它是一个指针数组，其中的键是默认指针事件映射的子集。

## `$touch`中可用的类型

以下是`$touch`中可用的类型 -

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| `type` | `string` | 这将告诉您事件的类型。例如 - `touchmove`、`touchstart`、`touchend`、`touchcancel` |
| `timestamp` | `date` | 触摸发生时的时间戳 |
| `duration` | `integer` | 当前触摸事件与触摸开始的区别 |
| `startX` | `float` | `touchstart`的X坐标 |
| `startY` | `float` | `touchstart`的Y坐标 |
| `prevX` | `float` | 先前发生的`touchstart`或`touchmove`的X坐标 |
| `prevY` | `float` | 先前发生的`touchstart`或`touchmove`的Y坐标 |
| `x` | `float` | 触摸事件的X坐标 |
| `y` | `float` | 触摸事件的Y坐标 |
| `step` | `float` | `prevX`,`prevY`与`x`,`y`点之间的距离 |
| `stepX` | `float` | `prevX`和`x`点之间的距离 |
| `stepY` | `float` | `prevY`和`y`点之间的距离 |
| `velocity` | `float` | 每秒触摸事件的像素速度 |
| `avgVelocity` | `float` | 每秒触摸启动事件的平均速度 |
| `distance` | `float` | `startX`、`startY`和`x`,`y`点之间的距离 |
| `distanceX` | `float` | `startX`和`x`点之间的距离 |
| `distanceY` | `float` | `startY`和`y`点之间的距离 |
| `total` | `float` | 总移动，即跨设备完成的水平和垂直移动 |
| `totalX` | `float` | 总运动，即水平方向。还包括转向和方向改变 |
| `totalY` | `float` | 总运动，即垂直方向。还包括转向和方向改变 |
| `direction` | `float` | 触摸的左、上、下、右方向位置 |
| `angle` | `float` | 与x轴和y轴的角度（以度为单位） |

这是一个显示触摸类型的工作示例。

**index.html**
```
<!DOCTYPE html>
<html>
   <head>
      <meta charset="utf-8" />
      <title>Mobile Angular UI Demo</title>
      <meta http-equiv="X-UA-Compatible" content="IE=edge,chrome=1" />
      <meta name="apple-mobile-web-app-capable" content="yes" />
      <meta name="viewport" content="user-scalable=no, initial-scale=1.0, maximum-scale=1.0, minimal-ui" />
      <meta name="apple-mobile-web-app-status-bar-style" content="yes" />
      <link rel="shortcut icon" href="/assets/img/favicon.png" type="image/x-icon" />
      <link rel="stylesheet" href="node_modules/mobile-angular-ui/dist/css/mobile-angular-ui-hover.min.css" />
      <link rel="stylesheet" href="node_modules/mobile-angular-ui/dist/css/mobile-angular-ui-base.min.css" />
      <link rel="stylesheet" href="node_modules/mobile-angular-ui/dist/css/mobile-angular-ui-desktop.min.css" />
      <script src="node_modules/angular/angular.min.js"></script>
      <script src="node_modules/angular-route/angular-route.min.js"></script>
      <script src="node_modules/mobile-angular-ui/dist/js/mobile-angular-ui.min.js"></script>
      <script src="node_modules/angular-route/angular-route.min.js"></script>
      <script src="node_modules/mobile-angular-ui/dist/js/mobile-angular-ui.gestures.min.js"></script>
      <link rel="stylesheet" href="src/css/app.css" />
      <script src="src/js/app.js"></script>
      <style>
         a.active {
            color: blue;
         }
      </style>
   </head>

<body ng-app="myFirstApp" ng-controller="MainController" class="listening">

<!-- Sidebars -->
      <div class="sidebar sidebar-left ">
         <div class="scrollable">
            <h1 class="scrollable-header app-name">Tutorials</h1>
            <div class="scrollable-content">
               <div class="list-group" ui-turn-off='uiSidebarLeft'>
                  <a class="list-group-item" href="/">Home Page </a>
                  <a class="list-group-item" href="#/academic"><i class ="fa fa-caret-right"></i>Academic Tutorials </a>
                  <a class="list-group-item" href="#/bigdata"><i class ="fa fa-caret-right"></i>Big Data & Analytics </a>
                  <a class="list-group-item" href="#/computerProg"><i class="fa fa-caret-right"></i>Computer Programming </a>
                  <a class="list-group-item" href="#/computerscience"><i class="fa fa-caret-right"></i>Computer Science </a>
                  <a class="list-group-item" href="#/databases"><i class="fa fa-caret-right"></i>Databases </a>
                  <a class="list-group-item" href="#/devops"><i class="fa fa-caret-right"></i>DevOps </a>
               </div>
            </div>
         </div>
      </div>
      <div class="sidebar sidebar-right">
         <div class="scrollable">
            <h1 class="scrollable-header app-name">eBooks</h1>
            <div class="scrollable-content">
               <div class="list-group" ui-toggle="uiSidebarRight">
                  <a class="list-group-item" href="#/php"><i class="fa fa-caret-right"></i>PHP </a>
                  <a class="list-group-item" href="#/Javascript"><i class="fa fa-caret-right"></i>Javascript </a>
               </div>
            </div>
         </div>
      </div>
      <div class="app">
         <div class="navbar navbar-app navbar-absolute-top">
            <div class="navbar-brand navbar-brand-center" ui-yield-to="title">
               TutorialsPoint
            </div>
            <div class="btn-group pull-left">
               <div ui-toggle="uiSidebarLeft" class="btn sidebar-left-toggle">
                  <i class="fa fa-th-large "></i> Tutorials
               </div>
            </div>
            <div class="btn-group pull-right" ui-yield-to="navbarAction">
               <div ui-toggle="uiSidebarRight" class="btn sidebar-right-toggle">
                  <i class="fal fa-search"></i> eBooks
               </div>
            </div>
         </div>
         <div class="navbar navbar-app navbar-absolute-bottom">
            <div class="btn-group justified">
               <a ui-turn-on="aboutus_modal" class="btn btn-navbar"><i class="fal fa-globe"></i> About us</a>
               <a ui-turn-on="contactus_overlay" class="btn btn-navbar"><i class="fal fa-map-marker-alt"></i> Contact us</a>
            </div>
         </div>

<!-- App body -->
         <div class='app-body'>
            <div class='app-content'>
               <ng-view></ng-view>
            </div>
         </div>
      </div><!-- ~ .app -->

<!-- Modals and Overlays -->
      <div ui-yield-to="modals"></div>
   </body>
</html>
```

`app.js`中添加了`touchtest`指令，该指令使用`$touch.bind`方法。
```
directive('touchtest', ['$touch', function($touch) {
   return {
      restrict: 'C',
      link: function($scope, elem) {
         $scope.touch=null;
         $touch.bind(elem, {
            start: function(touch) {
               $scope.containerRect=elem[0].getBoundingClientRect();
               $scope.touch=touch;
               $scope.$apply();
            },
            cancel: function(touch) {
               $scope.touch=touch;
               $scope.$apply();
            },
            move: function(touch) {
               $scope.touch=touch;
               $scope.$apply();
            },
            end: function(touch) {
               $scope.touch=touch;
               $scope.$apply();
            }
         });
      }
   };
}]);
```

`app.js`中的完整代码如下 -
```
/* eslint no-alert: 0 */
```

# AngularJS 模块定义与触摸事件示例

以下是定义模块的代码，该模块依赖于 `mobile-angular-ui`。

```javascript
'use strict';
//
// Here is how to define your module
// has dependent on mobile-angular-ui
//
var app=angular.module('myFirstApp', ['ngRoute',
   'mobile-angular-ui',
   'mobile-angular-ui.gestures',
]);
app.config(function($routeProvider, $locationProvider) {
   $routeProvider
   .when("/", {
      templateUrl : "src/home/home.html"
   });
   $locationProvider.html5Mode({enabled:true, requireBase:false});
});
app.directive('touchtest', ['$touch', function($touch) {
   return {
      restrict: 'C',
      link: function($scope, elem) {
         $scope.touch=null;
         $touch.bind(elem, {
            start: function(touch) {
               $scope.containerRect=elem[0].getBoundingClientRect();
               $scope.touch=touch;
               $scope.$apply();
            },
            cancel: function(touch) {
               $scope.touch=touch;
               $scope.$apply();
            },
            move: function(touch) {
               $scope.touch=touch;
               $scope.$apply();
            },
            end: function(touch) {
               $scope.touch=touch;
               $scope.$apply();
            }
         });
      }
   };
}]);
app.controller('MainController', function($rootScope, $scope, $routeParams) {
   $scope.msg="Welcome to TutorialsPoint!";
});
```

## HTML 模板 (`src/home/home.html`)

指令 `touchtest` 在 HTML 中使用，如下所示：

```html
<div class="section touchtest">
   <h4>Touch Around on the screen to see the values changing</h4>
   <div>
      <p>type: {{touch.type}}</p>
      <p>direction: {{touch.direction == null ? '-' : touch.direction}}</p>
      <p>point: [{{touch.x}}, {{touch.y}}]</p>
      <p>step: {{touch.step}} [{{touch.stepX}}, {{touch.stepY}}]</p>
      <p>distance: {{touch.distance}} [{{touch.distanceX}}, {{touch.distanceY}}]</p>
      <p>total: {{touch.total}} [{{touch.totalX}}, {{touch.totalY}}]</p>
      <p>velocity: {{touch.velocity}} px/sec</p>
      <p>averageVelocity: {{touch.averageVelocity}} px/sec</p>
      <p>angle: {{touch.angle == null ? '-' : touch.angle}} deg</p>
   </div>
</div>
```

## 浏览器显示效果

现在让我们测试浏览器中的显示。结果屏幕如下：

![触摸事件](img/ddb83ed830e76ad1ed7e51edd8ad6966.png)