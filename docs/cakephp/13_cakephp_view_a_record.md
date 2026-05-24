# CakePHP - 查看记录

* * *

**要查看数据库的记录，我们首先需要使用TableRegistry**类来获取一个表。**我们可以使用get()**方法从注册表中获取实例。get **()**方法将以数据库表的名称作为参数。

现在，这个新实例用于使用 find() 方法从数据库中查找记录。此方法将返回请求表中的所有记录。

## 例子

**在config/routes.php**文件中进行更改，如以下代码所示。

### 配置/routes.php

```
<?php
use Cake\Http\Middleware\CsrfProtectionMiddleware;
use Cake\Routing\Route\DashedRoute;
use Cake\Routing\RouteBuilder;
$routes->setRouteClass(DashedRoute::class);
$routes->scope('/', function (RouteBuilder $builder) {
   $builder->registerMiddleware('csrf', new CsrfProtectionMiddleware([
      'httpOnly' => true,
   ]));
   $builder->applyMiddleware('csrf');
   //$builder->connect('/pages',['controller'=>'Pages','action'=>'display', 'home']);
   $builder->connect('/users', ['controller' => 'Users', 'action' => 'index']);
   $builder->fallbacks();
});

```

在src/Controller/UsersController.php创建一个**UsersController.php文件****。**将以下代码复制到控制器文件中。

### src/controller/UsersController.php

```
<?php
   namespace App\Controller;
   use App\Controller\AppController;
   use Cake\ORM\TableRegistry;
   use Cake\Datasource\ConnectionManager;
   class UsersController extends AppController{
      public function index(){
         $users = TableRegistry::get('users');
         $query = $users->find();
         $this->set('results',$query);
      }
   }
?>

```

在src/Template 处创建一个**Users目录****，**如果已经创建则忽略，并在该目录下创建一个名为 index.php 的**View**文件**。**将以下代码复制到该文件中。

### src/模板/用户/index.ctp

```
<a href="add">Add User</a>
<table>
   <tr>
      <td>ID</td>
      <td>Username</td>
      <td>Password</td>
      <td>Edit</td>
      <td>Delete</td>
   </tr>
   <?php
      foreach ($results as $row):
      echo "<tr><td>".$row->id."</td>";
      echo "<td<".$row-<username."</td>";
      echo "<td>".$row->password."</td>";
      echo "<td><a href='".$this-<Url->build(["controller" => "Users","action" => "edit",$row->id])."'>Edit</a></td>";
      echo "<td><a href='".$this->Url->build(["controller" => "Users","action" => "delete",$row->id])."'>Delete</a></td></tr>";
      endforeach;
   ?>
</table>

```

通过访问以下 URL http://localhost/cakephp4/users 来执行上面的示例

## 输出

执行后，上面的 URL 将给出以下输出。

![执行后](img/7bf471ee4bea8d7b10b49eaccd31614c.png)