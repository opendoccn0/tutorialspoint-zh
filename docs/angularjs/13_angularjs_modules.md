# AngularJS - 模块

* * *

AngularJS 支持模块化方法。模块用于将服务、控制器、应用程序等逻辑与代码分离，并保持代码干净。我们在单独的 js 文件中定义模块，并根据 module.js 文件命名它们。在下面的示例中，我们将创建两个模块 -

*   **应用程序模块**- 用于使用控制器初始化应用程序。

*   **控制器模块**- 用于定义控制器。

## 应用模块

*这是一个名为mainApp.js*的文件，其中包含以下代码 -

```
var mainApp = angular.module("mainApp", []);

```

在这里，我们使用 angular.module 函数声明一个应用程序**mainApp**模块，并向其传递一个空数组。该数组通常包含依赖模块。

## 控制器模块

### 学生控制器.js

```
mainApp.controller("studentController", function($scope) {
   $scope.student = {
      firstName: "Mahesh",
      lastName: "Parashar",
      fees:500,

      subjects:[
         {name:'Physics',marks:70},
         {name:'Chemistry',marks:80},
         {name:'Math',marks:65},
         {name:'English',marks:75},
         {name:'Hindi',marks:67}
      ],
      fullName: function() {
         var studentObject;
         studentObject = $scope.student;
         return studentObject.firstName + " " + studentObject.lastName;
      }
   };
});

```

在这里，我们使用 mainApp.controller 函数声明一个控制器**StudentController模块。**

## 使用模块

```
<div ng-app = "mainApp" ng-controller = "studentController">
   ...
   <script src = "mainApp.js"></script>
   <script src = "studentController.js"></script>

</div>

```

在这里，我们使用 ng-app 指令来使用应用程序模块，并使用 ngcontroller 指令来使用控制器。我们在 HTML 主页面中导入 mainApp.js 和 StudentController.js。

## 例子

以下示例显示了上述所有模块的使用。

### testAngularJS.htm

[*现场演示*](https://tpcg.io/UklCNv) *```
<html>
   <head>
      <title>Angular JS Modules</title>
      <script src = "https://ajax.googleapis.com/ajax/libs/angularjs/1.3.14/angular.min.js"></script>
      <script src = "/angularjs/src/module/mainApp.js"></script>
      <script src = "/angularjs/src/module/studentController.js"></script>

      <style>
         table, th , td {
            border: 1px solid grey;
            border-collapse: collapse;
            padding: 5px;
         }
         table tr:nth-child(odd) {
            background-color: #f2f2f2;
         }
         table tr:nth-child(even) {
            background-color: #ffffff;
         }
      </style>
   </head>

   <body>
      <h2>AngularJS Sample Application</h2>
      <div ng-app = "mainApp" ng-controller = "studentController">

         <table border = "0">
            <tr>
               <td>Enter first name:</td>
               <td><input type = "text" ng-model = "student.firstName"></td>
            </tr>
            <tr>
               <td>Enter last name: </td>
               <td><input type = "text" ng-model = "student.lastName"></td>
            </tr>
            <tr>
               <td>Name: </td>
               <td>{{student.fullName()}}</td>
            </tr>
            <tr>
               <td>Subject:</td>

               <td>
                  <table>
                     <tr>
                        <th>Name</th>
                        <th>Marks</th>
                     </tr>
                     <tr ng-repeat = "subject in student.subjects">
                        <td>{{ subject.name }}</td>
                        <td>{{ subject.marks }}</td>
                     </tr>
                  </table>
               </td>
            </tr>
         </table>
      </div>

   </body>
</html>

```

### mainApp.js

```
var mainApp = angular.module("mainApp", []);

```

### 学生控制器.js

```
mainApp.controller("studentController", function($scope) {
   $scope.student = {
      firstName: "Mahesh",
      lastName: "Parashar",
      fees:500,

      subjects:[
         {name:'Physics',marks:70},
         {name:'Chemistry',marks:80},
         {name:'Math',marks:65},
         {name:'English',marks:75},
         {name:'Hindi',marks:67}
      ],
      fullName: function() {
         var studentObject;
         studentObject = $scope.student;
         return studentObject.firstName + " " + studentObject.lastName;
      }
   };
});

```

## 输出

在 Web 浏览器中打开文件*textAngularJS.htm 。*查看结果。

[/angularjs/src/module/index.htm](/angularjs/src/module/index.htm)*