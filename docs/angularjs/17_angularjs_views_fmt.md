# AngularJS - 视图

AngularJS 通过单个页面上的多个视图支持单页面应用程序。为此，AngularJS 提供了 `ng-view` 和 `ng-template` 指令以及 `$routeProvider` 服务。

## ng-view 指令

`ng-view` 指令只是创建一个占位符，可以根据配置放置相应的视图（HTML 或 `ng-template` 视图）。

## 用法

在主模块中使用 `ng-view` 定义一个 `div`。

```html
<div ng-app = "mainApp">
   ...
   <div ng-view></div>

</div>    
```

## ng-模板指令

`ng-template` 指令用于使用 `script` 标签创建 HTML 视图。它包含 `id` 属性，`$routeProvider` 使用该属性将视图与控制器映射。

## 用法

在主模块中定义类型为 `ng-template` 的脚本块。

```html
<div ng-app = "mainApp">
   ...

   <script type = "text/ng-template" id = "addStudent.htm">
      <h2> Add Student </h2>
      {{message}}
   </script>

</div>    
```

## $routeProvider服务

`$routeProvider` 是一个关键服务，它设置 URL 的配置，将它们映射到相应的 HTML 页面或 `ng-template`，并附加一个控制器。

## 用法1

在主模块中定义类型为 `ng-template` 的脚本块。

```html
<div ng-app = "mainApp"> 
   ... 
   <script type = "text/ng-template" id = "addStudent.htm"> 
      <h2> Add Student </h2> 
      {{message}} 
   </script>  
</div>
```

### 用法2

使用主模块定义脚本块并设置路由配置。

```javascript
var mainApp = angular.module("mainApp", ['ngRoute']);

mainApp.config(['$routeProvider', function($routeProvider) {
   $routeProvider

   .when('/addStudent', {
      templateUrl: 'addStudent.htm', controller: 'AddStudentController'
   })
   .when('/viewStudents', {
      templateUrl: 'viewStudents.htm', controller: 'ViewStudentsController'
   })
   .otherwise ({
      redirectTo: '/addStudent'
   });

}]);
```

在上面的例子中考虑以下几点很重要 -

*   `$routeProvider` 被定义为 `mainApp` 模块配置下的一个函数，使用 key 作为“`$routeProvider`”。
*   `$routeProvider.when` 定义了一个 URL“`/addStudent`”，该 URL 映射到“`addStudent.htm`”。`addStudent.htm` 应与 HTML 主页面位于同一路径中。如果未定义 HTML 页面，则需要将 `ng-template` 与 `id="addStudent.htm"` 一起使用。我们使用了 `ng-template`。
*   “`otherwise`”用于设置默认视图。
*   “`controller`”用于设置视图对应的控制器。

## 例子

以下示例显示了上述所有指令的使用。

### testAngularJS.htm

`现场演示`

```html
<html>
   <head>
      <title>Angular JS Views</title>
      <script src = "https://ajax.googleapis.com/ajax/libs/angularjs/1.3.14/angular.min.js"></script>
      <script src = "https://ajax.googleapis.com/ajax/libs/angularjs/1.3.14/angular-route.min.js">
      </script>
   </head>

   <body>
      <h2>AngularJS Sample Application</h2>
      <div ng-app = "mainApp">
         <p><a href = "#addStudent">Add Student</a></p>
         <p><a href = "#viewStudents">View Students</a></p>
         <div ng-view></div>

         <script type = "text/ng-template" id = "addStudent.htm">
            <h2> Add Student </h2>
            {{message}}
         </script>

         <script type = "text/ng-template" id = "viewStudents.htm">
            <h2> View Students </h2>
            {{message}}
         </script>
      </div>

      <script>
         var mainApp = angular.module("mainApp", ['ngRoute']);
         mainApp.config(['$routeProvider', function($routeProvider) {
            $routeProvider

            .when('/addStudent', {
               templateUrl: 'addStudent.htm',
               controller: 'AddStudentController'
            })
            .when('/viewStudents', {
               templateUrl: 'viewStudents.htm',
               controller: 'ViewStudentsController'
            })
            .otherwise({
               redirectTo: '/addStudent'
            });
         }]);
         mainApp.controller('AddStudentController', function($scope) {
            $scope.message = "This page will be used to display add student form";
         });
         mainApp.controller('ViewStudentsController', function($scope) {
            $scope.message = "This page will be used to display all the students";
         });
      </script>

   </body>
</html>
```

## 输出

在 Web 浏览器中打开文件 `testAngularJS.htm` 并查看结果。

`/angularjs/src/views.htm`