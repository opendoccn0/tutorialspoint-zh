# CakePHP - 删除一条记录

* * *

**要删除数据库中的记录，我们首先需要使用TableRegistry**类获取表。**我们可以使用get()**方法从注册表中获取实例。get() 方法将以数据库表的名称作为参数。现在，这个新实例用于获取我们要删除的特定记录。

使用这个新实例调用**get()**方法并传递主键以查找将保存在另一个实例中的记录。使用TableRegistry类的实例调用**delete**方法从数据库中删除记录。

## 例子

在 config/routes.php 文件中进行更改，如以下代码所示。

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
   $builder->connect('/users/delete', ['controller' => 'Users', 'action' => 'delete']);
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
      public function delete($id){
         $users_table = TableRegistry::get('users');
         $users = $users_table->get($id);
         $users_table->delete($users);
         echo "User deleted successfully.";
         $this->setAction('index');
      }
   }
?>

```

**只需在Users**目录下创建一个名为 delete.ctp 的空**View**文件**。**

 ****### src/模板/用户/delete.ctp

在src/Template 处创建一个**Users目录****，**如果已经创建则忽略，并在该目录下创建一个名为 index.ctp 的**View**文件**。**将以下代码复制到该文件中。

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
      echo "<td>".$row->username."</td>";
      echo "<td>".$row->password."</td>";
      echo "<td><a href='".$this->Url->build(["controller" => "Users","action" => "edit",$row->id])."'>Edit</a></td>";
      echo "<td><a href='".$this->Url->build(["controller" => "Users","action" => "delete",$row->id])."'>Delete</a></td></tr>";
      endforeach;
   ?>
</table>

```

通过访问以下 URL 并单击**“删除”链接**来删除记录来执行上述示例。

http://localhost:85/CakePHP/users

## 输出

访问上述 URL 并单击删除链接后，您将收到以下输出，您可以在其中删除记录。

![删除链接](img/f14905699e4c16d5c35f1a3561cba2d8.png)

单击“删除”链接即可删除该记录。

![用户已删除](img/76d0dee0b2dc9ea65e4444c1bc510ef9.png)****