# AngularJS-Ajax

AngularJS 提供了 `$http` 控件，它作为从服务器读取数据的服务。服务器进行数据库调用以获取所需的记录。AngularJS 需要 JSON 格式的数据。数据准备好后，可以使用 `$http` 通过以下方式从服务器获取数据 -

```javascript
function studentController($scope,$https:) {
   var url = "data.txt";

   $https:.get(url).success( function(response) {
      $scope.students = response; 
   });
}
```

此处，文件 `data.txt` 包含学生记录。`$http` 服务进行 ajax 调用并为其属性学生设置响应。Students 模型可用于在 HTML 中绘制表格。

## 例子

### 数据.txt

```json
[
   {
      "Name" : "Mahesh Parashar",
      "RollNo" : 101,
      "Percentage" : "80%"
   },
   {
      "Name" : "Dinkar Kad",
      "RollNo" : 201,
      "Percentage" : "70%"
   },
   {
      "Name" : "Robert",
      "RollNo" : 191,
      "Percentage" : "75%"
   },
   {
      "Name" : "Julian Joe",
      "RollNo" : 111,
      "Percentage" : "77%"
   }
]
```

### testAngularJS.htm

[现场演示](https://tpcg.io/A6AD1n)

```html
<html>
   <head>
      <title>Angular JS Includes</title>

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
      <div ng-app = "" ng-controller = "studentController">

         <table>
            <tr>
               <th>Name</th>
               <th>Roll No</th>
               <th>Percentage</th>
            </tr>

            <tr ng-repeat = "student in students">
               <td>{{ student.Name }}</td>
               <td>{{ student.RollNo }}</td>
               <td>{{ student.Percentage }}</td>
            </tr>
         </table>
      </div>

      <script>
         function studentController($scope,$http) {
            var url = "/data.txt";

            $http.get(url).then( function(response) {
               $scope.students = response.data;
            });
         }
      </script>

      <script src = "https://ajax.googleapis.com/ajax/libs/angularjs/1.2.15/angular.min.js">
      </script>

   </body>
</html>
```

## 输出

要执行此示例，您需要将 `testAngularJS.htm` 和 `data.txt` 文件部署到 Web 服务器。在 Web 浏览器中使用服务器的 URL打开文件 `testAngularJS.htm` 并查看结果。

[/angularjs/src/ajax.htm](/angularjs/src/ajax.htm)