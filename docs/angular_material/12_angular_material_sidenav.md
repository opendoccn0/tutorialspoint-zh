# 角度材质 - SideNav

* * *

md **-sidenav**是一个 Angular 指令，用于显示可以通过编程方式显示或隐藏的容器组件。默认情况下，它会滑出主内容区域的顶部。

## 属性

**下表列出了md-sidenav**不同属性的参数及说明

 **| 先生编号 | 参数及说明 |
| 1 | **md-打开**与侧导航是否打开相关的模型。 |
| 2 | **md-组件 ID**与 $mdSidenav 服务一起使用的 componentId。 |
| 3 | **md-已锁定-打开**当此表达式求值为 true 时，侧导航“锁定打开”：它落入内容流中，而不是出现在内容流上方。这会覆盖 is-open 属性。$mdMedia() 服务暴露给 is-locked-open 属性，可以给它一个媒体查询或 sm、gt-sm、md、gt-md、lg 或 gt-lg 预设之一。**例子**- 
```
<md-sidenav md-is-locked-open = "shouldLockOpen"></md-sidenav>
<md-sidenav md-is-locked-open = "$mdMedia('min-width: 1000px')"></mdsidenav>
<md-sidenav md-is-locked-open = "$mdMedia('sm')"></md-sidenav> <!--(locks open on small screens)-->

```

 |

## 例子

以下示例展示了**md-sidenav**的使用以及**sidenav**组件的使用。

***am_sidenav.htm***

[*现场演示*](https://tpcg.io/hKageY) *```
<html lang = "en">
   <head>
      <link rel = "stylesheet" href = "https://ajax.googleapis.com/ajax/libs/angular_material/1.0.0/angular-material.min.css">
      <script src = "https://ajax.googleapis.com/ajax/libs/angularjs/1.4.8/angular.min.js"></script>
      <script src = "https://ajax.googleapis.com/ajax/libs/angularjs/1.4.8/angular-animate.min.js"></script>
      <script src = "https://ajax.googleapis.com/ajax/libs/angularjs/1.4.8/angular-aria.min.js"></script>
      <script src = "https://ajax.googleapis.com/ajax/libs/angularjs/1.4.8/angular-messages.min.js"></script>
      <script src = "https://ajax.googleapis.com/ajax/libs/angular_material/1.0.0/angular-material.min.js"></script>
      <link rel = "stylesheet" href = "https://fonts.googleapis.com/icon?family=Material+Icons">

      <script language = "javascript">
         angular
            .module('firstApplication', ['ngMaterial'])
            .controller('sideNavController', sideNavController);

         function sideNavController ($scope, $mdSidenav) {
            $scope.openLeftMenu = function() {
               $mdSidenav('left').toggle();
            };

            $scope.openRightMenu = function() {
               $mdSidenav('right').toggle();
            };
         }	  
      </script>      
   </head>

   <body ng-app = "firstApplication"> 
      <div id = "sideNavContainer" ng-controller = "sideNavController as ctrl"
         layout = "row" ng-cloak>
         <md-sidenav md-component-id = "left" class = "md-sidenav-left">
            Welcome to TutorialsPoint.Com</md-sidenav>

         <md-content>           
            <md-button ng-click = "openLeftMenu()">Open Left Menu</md-button>
            <md-button ng-click = "openRightMenu()">Open Right Menu</md-button>
         </md-content>

         <md-sidenav md-component-id = "right" class = "md-sidenav-right">
            <md-button href = "http://google.com">Google</md-button>
         </md-sidenav>
      </div>
   </body>
</html>

```

## 结果

验证结果。

[/angular_material/src/am_sidenav.htm](/angular_material/src/am_sidenav.htm)***