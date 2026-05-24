# CakePHP - 服务

* * *

本章介绍有关 CakePHP 中可用的身份验证过程的信息。

## 验证

身份验证是识别正确用户的过程。CakePHP 支持三种类型的身份验证。

*   **FormAuthenticate** - 它允许您根据表单 POST 数据对用户进行身份验证。通常，这是用户输入信息的登录表单。这是默认的身份验证方法。

*   **BasicAuthenticate** - 它允许您使用基本 HTTP 身份验证对用户进行身份验证

*   **DigestAuthenticate** - 它允许您使用摘要 HTTP 身份验证对用户进行身份验证。

### 表单验证示例

在 config/routes.php 文件中进行更改，如以下代码所示。

**配置/routes.php**

```
<?php
use Cake\Core\Plugin;
use Cake\Routing\RouteBuilder;
use Cake\Routing\Router;
Router::defaultRouteClass('DashedRoute');
Router::scope('/', function (RouteBuilder $routes) {
   $routes->connect('/auth',['controller'=>'Authexs','action'=>'index']);
   $routes->connect('/login',['controller'=>'Authexs','action'=>'login']);
   $routes->connect('/logout',['controller'=>'Authexs','action'=>'logout']);
   $routes->fallbacks('DashedRoute');
});
Plugin::routes();

```

更改 AppController.php 文件的代码，如以下程序所示。

**src/Controller/AppController.php**

```
<?php
namespace App\Controller;
use Cake\Controller\Controller;
use Cake\Event\Event;
use Cake\Controller\Component\AuthComponent;
class AppController extends Controller {
   public function initialize() {
      parent::initialize();
      $this->loadComponent('RequestHandler');
      $this->loadComponent('Flash');
         $this->loadComponent('Auth', [
            'authenticate' => [
               'Form' => [
                  'fields' => [
               'username' => 'username',
               'password' => 'password'
            ]
         ]
      ],
      'loginAction' => [
         'controller' => 'Authexs',
         'action' => 'login'
      ],
      'loginRedirect' => [
         'controller' => 'Authexs',
         'action' => 'index'
      ],
      'logoutRedirect' => [
         'controller' => 'Authexs',
         'action' => 'login'
      ]
   ]);
}
public function beforeFilter(Event $event) {
      $this->Auth->allow(['index','view']);
      $this->set('loggedIn', $this->Auth->user());
   }
}

```

在 src/Controller/AuthexsController.php创建**AuthexsController.php**文件**。**将以下代码复制到控制器文件中。

**src/Controller/AuthexsController.php**

```
<?php
namespace App\Controller;
use App\Controller\AppController;
use Cake\ORM\TableRegistry;
use Cake\Datasource\ConnectionManager;
use Cake\Event\Event;
use Cake\Auth\DefaultPasswordHasher;
class AuthexsController extends AppController {
   var $components = array('Auth');
   public function index(){
   }
   public function login(){
      if($this->request->is('post')) {
         $user = $this->Auth->identify();
         if($user){
            $this->Auth->setUser($user);
            return $this->redirect($this->Auth->redirectUrl());
         } else
         $this->Flash->error('Your username or password is incorrect.');
      }
   }
   public function logout(){
      return $this->redirect($this->Auth->logout());
   } 
}
?>

```

在**src/Template**处创建一个目录**Authexs**，并在该目录下创建一个名为**login.php的****视图**文件。将以下代码复制到该文件中。

 ********src/模板/Authexs/login.php**

```
<?php
   echo $this->Form->create();
   echo $this->Form->control('username');
   echo $this->Form->control('password');
   echo $this->Form->button('Submit');
   echo $this->Form->end();
?>

```

创建另一个名为 logout.php 的**视图**文件**。**将以下代码复制到该文件中。

**src/模板/Authexs/logout.php**

```
You are successfully logged out.

```

创建另一个名为index.php 的**视图**文件**。**将以下代码复制到该文件中。

**src/模板/Authexs/index.php**

```
You are successfully logged in. 
<?php 
   echo $this->Html->link('logout',[
      "controller" => "Authexs","action" => "logout"
   ]); 
?>

```

通过访问以下 URL 来执行上述示例。

http://localhost/cakephp4/auth

### 输出

由于身份验证已经完成，一旦您尝试访问上述网址，您将被重定向到如下所示的登录页面。

![验证](img/0d29a1acac26a688895b40b442625ec5.png)

提供正确的凭据后，您将登录并重定向到如下所示的屏幕。

![重定向](img/f55fab987abd47b1b71eeb8eff9d909d.png)

单击**注销**链接后，您将再次重定向到登录屏幕。******