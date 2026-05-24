# AngularJS - 服务

* * *

AngularJS 使用服务架构支持关注点分离的概念。服务是 JavaScript 函数，仅负责执行特定任务。这使得它们成为可维护和可测试的独立实体。控制器和过滤器可以根据需要调用它们。服务通常使用 AngularJS 的依赖注入机制来注入。

AngularJS 提供了许多内置服务。例如，$http、$route、$window、$location等。每个服务负责一个特定的任务，例如$http用于进行ajax调用以获取服务器数据，$route用于定义路由信息等。内置服务始终以 $ 符号为前缀。

创建服务有两种方法 -

*   工厂
*   服务

## 使用工厂方法

在这个方法中，我们首先定义一个工厂，然后为其分配方法。

```
var mainApp = angular.module("mainApp", []);
mainApp.factory('MathService', function() {
   var factory = {};

   factory.multiply = function(a, b) {
      return a * b
   }

   return factory;
}); 

```

## 使用服务方法

在此方法中，我们定义一个服务，然后为其分配方法。我们还向它注入一个已经可用的服务。

```
mainApp.service('CalcService', function(MathService) {
   this.square = function(a) {
      return MathService.multiply(a,a);
   }
});

```

## 例子

以下示例显示了上述所有指令的使用 -

### testAngularJS.htm

[*现场演示*](https://tpcg.io/WUla3b) *```
<html>
   <head>
      <title>Angular JS Services</title>
      <script src = "https://ajax.googleapis.com/ajax/libs/angularjs/1.3.14/angular.min.js">
      </script>
   </head>

   <body>
      <h2>AngularJS Sample Application</h2>

      <div ng-app = "mainApp" ng-controller = "CalcController">
         <p>Enter a number: <input type = "number" ng-model = "number" /></p>
         <button ng-click = "square()">X<sup>2</sup></button>
         <p>Result: {{result}}</p>
      </div>

      <script>
         var mainApp = angular.module("mainApp", []);

         mainApp.factory('MathService', function() {
            var factory = {};

            factory.multiply = function(a, b) {
               return a * b
            }
            return factory;
         });
         mainApp.service('CalcService', function(MathService) {
            this.square = function(a) {
               return MathService.multiply(a,a);
            }
         });
         mainApp.controller('CalcController', function($scope, CalcService) {
            $scope.square = function() {
               $scope.result = CalcService.square($scope.number);
            }
         });
      </script>

   </body>
</html>

```

## 输出

在 Web 浏览器中打开文件*testAngularJS.htm*并查看结果。

[/angularjs/src/services.htm](/angularjs/src/services.htm)*