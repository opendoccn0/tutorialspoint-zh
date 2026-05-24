# CakePHP - 更新记录

* * *

**要更新数据库中的记录，我们首先需要使用TableRegistry**类获取表。**我们可以使用get()**方法从注册表中获取实例。get **()**方法将以数据库表的名称作为参数。现在，这个新实例用于获取我们想要更新的特定记录。

使用这个新实例调用**get()**方法，并传递主键来查找记录，该记录将保存在另一个实例中。使用此实例设置要更新的新值，然后最后使用**TableRegistry类的实例调用****save()**方法来更新记录。

 **## 例子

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
   $builder->connect('/users/edit', ['controller' => 'Users', 'action' => 'edit']);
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
      public function edit($id){
         if($this->request->is('post')){
            $username = $this->request->getData('username');
            $password = $this->request->getData('password');
            $users_table = TableRegistry::get('users');
            $users = $users_table->get($id);
            $users->username = $username;
            $users->password = $password;
            if($users_table->save($users))
            echo "User is udpated";
            $this->setAction('index');
         } else {
            $users_table = TableRegistry::get('users')->find();
            $users = $users_table->where(['id'=>$id])->first();
            $this->set('username',$users->username);
            $this->set('password',$users->password);
            $this->set('id',$id);
         }
      }
   }
?>

```

在 src/Template 处创建一个**Users 目录，**如果已经创建则忽略，并在该目录下创建一个名为**index.php 的视图。**将以下代码复制到该文件中。

### src/模板/用户/index.php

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

在 Users 目录下创建另一个名为**edit.php的****View**文件，并将以下代码复制到其中。

 **### src/模板/用户/edit.php

```
<?php
   echo $this->Form->create(NULL,array('url'=>'/users/edit/'.$id));
   echo $this->Form->control('username',['value'=>$username]);
   echo $this->Form->control('password',['value'=>$password]);
   echo $this->Form->button('Submit');
   echo $this->Form->end();
?>

```

通过访问以下 URL 并单击**“编辑”链接**来编辑记录来执行上述示例。

http://localhost/cakephp4/users

## 输出

访问上述 URL 后，将显示 users 表中的记录，如下所示 -

![参观后](img/8878e60e4ec87121c0cdedaf1ecb70e2.png)

单击编辑按钮，它将显示以下屏幕 -

![编辑按钮](img/359976625c4a98e18b956aac22628d4b.png)

现在，我们将名称 Virat 更新为 Virat123 并提交详细信息。显示的下一个屏幕如下 -

![维拉特](img/886b0b9392b6421eceb8eb06520b52ba.png)****