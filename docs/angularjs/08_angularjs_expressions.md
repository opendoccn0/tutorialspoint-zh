# AngularJS - 表达式

* * *

表达式用于将应用程序数据绑定到 HTML。表达式写在双大括号内，例如 {{ expression}}。表达式的Behave类似于 ngbind 指令。AngularJS 表达式是纯 JavaScript 表达式，并在使用它们的地方输出数据。

## 使用数字

```
<p>Expense on Books : {{cost * quantity}} Rs</p>

```

## 使用字符串

```
<p>Hello {{student.firstname + " " + student.lastname}}!</p>

```

## 使用对象

```
<p>Roll No: {{student.rollno}}</p>

```

## 使用数组

```
<p>Marks(Math): {{marks[3]}}</p>

```

### 例子

以下示例显示了上述所有表达式的用法 -

### testAngularJS.htm

[*现场演示*](https://tpcg.io/9hoTis) *```
<html>
   <head>
      <title>AngularJS Expressions</title>
   </head>

   <body>
      <h1>Sample Application</h1>

      <div ng-app = "" ng-init = "quantity = 1;cost = 30; 
         student = {firstname:'Mahesh',lastname:'Parashar',rollno:101};
         marks = [80,90,75,73,60]">
         <p>Hello {{student.firstname + " " + student.lastname}}!</p>
         <p>Expense on Books : {{cost * quantity}} Rs</p>
         <p>Roll No: {{student.rollno}}</p>
         <p>Marks(Math): {{marks[3]}}</p>
      </div>

      <script src = "https://ajax.googleapis.com/ajax/libs/angularjs/1.3.14/angular.min.js">
      </script>

   </body>
</html>

```

## 输出

在 Web 浏览器中打开文件*testAngularJS.htm*并查看结果。

[/angularjs/src/expressions.htm](/angularjs/src/expressions.htm)*