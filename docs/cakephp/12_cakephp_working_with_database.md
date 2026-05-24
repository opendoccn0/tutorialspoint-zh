# CakePHP - 使用数据库

* * *

在 CakePHP 中使用数据库非常容易。本章我们将了解CRUD（创建、读取、更新、删除）操作。

此外，我们还需要在 config/app_local.php 文件中配置数据库**。**

```
'Datasources' => [
   'default' => [
      'host' => 'localhost',
      'username' => 'my_app',
      'password' => 'secret',
      'database' => 'my_app',
      'url' => env('DATABASE_URL', null),
   ],
   /*
      * The test connection is used during the test suite.
   */
   'test' => [
      'host' => 'localhost',
      //'port' => 'non_standard_port_number',
      'username' => 'my_app',
      'password' => 'secret',
      'database' => 'test_myapp',
      //'schema' => 'myapp',
   ],
],

```

默认连接具有以下详细信息 -

```
'host' => 'localhost',
   'username' => 'my_app',
   'password' => 'secret',
   'database' => 'my_app',

```

您可以根据您的选择更改详细信息，即主机、用户名、密码和数据库。

完成后，确保在 Datasources 对象的 config/app_local.php 中更新它。

现在，我们将继续上述详细信息，转到您的 phpmyadmin 或 mysql 数据库并创建用户 my_app ，如下所示 -

![我的应用程序](img/1cbad82593df83b16321ea70c7f20fd1.png)

授予必要的权限并保存。现在，我们有了 app_local.php 中提到的配置的数据库详细信息。当您检查 CakePHP 主页时，您应该看到以下内容 -

![应用程序本地](img/0c1ba01c8139d35843ac815e4fcb7fae.png)

现在，我们将在数据库中创建以下用户表。

```
CREATE TABLE `users` ( 
   `id` int(11) NOT NULL AUTO_INCREMENT,
   `username` varchar(50) NOT NULL, 
   `password` varchar(255) NOT NULL, PRIMARY KEY (`id`) 
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=latin1

```

## 插入一条记录

**要在数据库中插入一条记录，我们首先需要使用TableRegistry**类获取一个表。**我们可以使用get()**方法从注册表中获取实例。get **()**方法将以数据库表的名称作为参数。

这个新实例用于创建新实体。使用新实体的实例设置必要的值。现在我们必须使用**TableRegistry**类的实例调用**save()**方法，这将在数据库中插入新记录。

 **### 例子

**在config/routes.php**文件中进行更改，如以下程序所示。

**配置/routes.php**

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
   $builder->connect('/users/add', ['controller' => 'Users', 'action' => 'add']);
   $builder->fallbacks();
});

```

在src/Controller/UsersController.php创建一个**UsersController.php文件****。**将以下代码复制到控制器文件中。

**src/controller/UsersController.php**

```
<?php
namespace App\Controller;
use App\Controller\AppController;
use Cake\ORM\TableRegistry;
use Cake\Datasource\ConnectionManager;
use Cake\Auth\DefaultPasswordHasher;
class UsersController extends AppController{
   public function add(){
      if($this->request->is('post')){
         $username = $this->request->getData('username');
         $hashPswdObj = new DefaultPasswordHasher;
         $password = $hashPswdObj->hash($this->request->getData('password'));
         $users_table = TableRegistry::get('users');
         $users = $users_table->newEntity($this->request->getData());
         $users->username = $username;
         $users->password = $password;
         $this->set('users', $users);
         if($users_table->save($users))
         echo "User is added.";
      }
   }
}
?>

```

在**src/Template**处创建一个**Users**目录，并在该目录下创建一个名为 add.php 的**视图**文件。将以下代码复制到该文件中。

 ******src/模板/用户/add.php**

```
<?php
   echo $this->Form->create(NULL,array('url'=>'/users/add'));
   echo $this->Form->control('username');
   echo $this->Form->control('password');
   echo $this->Form->button('Submit');
   echo $this->Form->end();
?>

```

通过访问以下 URL 来执行上述示例。http://localhost/cakephp4/users/add

### 输出

执行后，您将收到以下输出。

![添加](img/303c09b79c6a444afc571b4698743537.png)

数据将保存在用户表中，如下所示 -

![显示所有](img/435ca64d276ee74fe6915cffcb919c0c.png)******