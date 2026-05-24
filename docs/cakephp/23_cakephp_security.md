# CakePHP - 安全性

* * *

安全性是构建 Web 应用程序时的另一个重要功能。它向网站用户保证他们的数据是安全的。CakePHP 提供了一些工具来保护您的应用程序。

## 加密与解密

CakePHP中的安全库提供了方法，通过这些方法我们可以加密和解密数据。以下是两种方法，它们用于相同的目的。

```
static Cake\Utility\Security::encrypt($text, $key, $hmacSalt = null)
static Cake\Utility\Security::decrypt($cipher, $key, $hmacSalt = null)

```

加密方法将以文本和密钥作为参数对数据进行加密，返回值将是带有 HMAC 校验和的加密值。

要对数据进行哈希处理，请使用**hash()方法。**以下是 hash() 方法的语法。

```
static Cake\Utility\Security::hash($string, $type = NULL, $salt = false)

```

## CSRF

CSRF 代表**跨站请求伪造**。通过启用 CSRF 组件，您可以免受攻击。CSRF 是 Web 应用程序中的常见漏洞。

它允许攻击者捕获并重放先前的请求，有时还可以使用图像标签或其他域上的资源提交数据请求。**只需将CsrfComponent**添加到组件数组即可启用 CSRF，如下所示 -

```
public function initialize(): void {
   parent::initialize();
   $this->loadComponent('Csrf');
}

```

CsrfComponent 与**FormHelper**无缝集成。每次使用 FormHelper 创建表单时，它都会插入一个包含 CSRF 令牌的隐藏字段。

虽然不建议这样做，但您可能希望在某些请求上禁用 CsrfComponent。**您可以在beforeFilter()**方法期间使用控制器的事件调度程序来执行此操作。

```
public function beforeFilter(Event $event) {
   $this->eventManager()->off($this->Csrf);
}

```

## 安全组件

安全组件为您的应用程序应用更严格的安全性。它提供了各种任务的方法，例如 -

*   **限制您的应用程序接受哪些 HTTP 方法**- 您应该始终验证在执行副作用之前使用的 HTTP 方法。您应该检查 HTTP 方法或使用**Cake\Network\Request::allowMethod()**以确保使用正确的 HTTP 方法。

*   **表单篡改保护**- 默认情况下，SecurityComponent 防止用户以特定方式篡改表单。SecurityComponent 将防止以下事情 -

    *   无法将未知字段添加到表单中。

    *   无法从表单中删除字段。

    *   隐藏输入中的值无法修改。

*   **要求使用 SSL** - 需要 SSL 保护的所有操作

*   **限制跨控制器通信**- 我们可以限制哪个控制器可以向该控制器发送请求。我们还可以限制哪些操作可以向该控制器的操作发送请求。

### 例子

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
   //$builder->connect('/pages',
      ['controller'=>'Pages','action'=>'display', 'home']);
   $builder->connect('login',['controller'=>'Logins','action'=>'index']);
   $builder->fallbacks();
});

```

在src/Controller/LoginsController.php创建一个**LoginsController.php文件****。**将以下代码复制到控制器文件中。

**src/Controller/LoginsController.php**

```
<?php
   namespace App\Controller;
   use App\Controller\AppController;
   class LoginsController extends AppController {
      public function initialize() : void {
         parent::initialize();
         $this->loadComponent('Security');
      }
         public function index(){
      }
   }
?>

```

在**src/Template处创建一个****Logins**目录，并在该目录下创建一个名为 index.php 的**视图**文件。将以下代码复制到该文件中。

 ******src/模板/登录/index.php**

```
<?php
   echo $this->Form->create(NULL,array('url'=>'/login'));
   echo $this->Form->control('username');
   echo $this->Form->control('password');
   echo $this->Form->button('Submit');
   echo $this->Form->end();
?>

```

通过访问以下 URL 执行上述示例 - http://localhost/cakephp4/login

### 输出

执行后，您将收到以下输出。

![提交登录](img/df17c32ecfb36246d16bcf5bf9659d91.png)****