# FuelPHP - HMVC 请求

* * *

**FuelPHP 提供了一个出色的功能，可以使用Request**类在同一应用程序内请求操作。这称为 HMVC 请求。它允许重用控制器逻辑。

## 创建 HMVC 请求

创建 HMVC 请求非常简单，只需创建具有所需 URL 的请求对象并调用执行方法即可，如下所示。

```
$list = Request::forge('employee/list/')->execute(); 
echo $list;  

$employee = Request::forge('employee/show/1')->execute(array('id' => '1')); 
echo $employee;

```

## 工作示例

让我们创建一个新控制器*Controller_HMVC*来测试 HMVC 功能。创建文件**Fuel/app/classes/controller/hmvc.php**并放置以下代码。

```
<?php 
   class Controller_HMVC extends Controller { 
      public function action_index() { 
         echo Request::forge('employee/list')->execute(); 
      } 
   }

```

在这里，我们刚刚通过 HMVC 请求调用了员工/列表页面并显示了结果。

## 结果

![员工名单](img/e2969fc1a30fb6c0c6b74cab627fda4d.png)