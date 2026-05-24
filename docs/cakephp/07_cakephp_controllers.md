# CakePHP - 控制器

* * *

顾名思义，控制器控制应用程序。它就像模型和视图之间的桥梁。控制器处理请求数据，确保调用正确的模型并呈现正确的响应或视图。

控制器类中的方法称为**actions**。每个控制器都遵循命名约定。Controller 类名称采用复数形式，驼峰式命名，并以 Controller — **PostsController**结尾。

## 应用控制器

AppConttroller类是**所有**应用程序控制器的父类。该类扩展了CakePHP 的**Controller**类。AppController 定义于**src/Controller/AppController.php。**该文件包含以下代码。

```
<?php
declare(strict_types=1);
namespace App\Controller;
use Cake\Controller\Controller;
class AppController extends Controller {
   public function initialize(): void {
      parent::initialize();
      $this->loadComponent('RequestHandler');
      $this->loadComponent('Flash');
   }
}

```

**AppController**可用于加载将在应用程序的每个控制器中使用的组件。在 AppController 中创建的属性和方法将在扩展它的所有控制器中可用。控制器构造函数末尾将调用initialize()方法来加载组件**。**

## 控制器动作

控制器类中的方法称为操作。这些操作负责为发出请求的浏览器/用户发送适当的响应。视图是通过动作的名称来呈现的，即控制器中的方法的名称。

### 例子

```
class RecipesController extends AppController {
   public function view($id) {
      // Action logic goes here.
   }
   public function share($customerId, $recipeId) {
      // Action logic goes here.
   }
   public function search($query) {
      // Action logic goes here.
   }
}

```

正如您在上面的示例中看到的，RecipesController**有**3 个操作 - **View**、 Share 和**Search**。

## 重定向

为了将用户重定向到同一控制器的另一个操作，我们可以使用 setAction() 方法。以下是 setAction() 方法的语法。

```
Cake\Controller\Controller::setAction($action, $args...)

```

以下代码将用户重定向到同一控制器的索引操作。

```
$this->setAction('index');

```

下面的例子展示了上述方法的用法。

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
   // Register scoped middleware for in scopes.
   $builder->registerMiddleware('csrf', new CsrfProtectionMiddleware([
      'httpOnly' => true,
   ]));
   $builder->applyMiddleware('csrf'); 
   $builder->connect('/redirect-controller',['controller'=>'Redirects','action'=>'action1']);
   $builder->connect('/redirect-controller2',['controller'=>'Redirects','action'=>'action2']);
   $builder->fallbacks();
});

```

在 src/Controller/RedirectsController.php创建一个**RedirectsController.php**文件。将以下代码复制到控制器文件中。

**src/Controller/RedirectsController.php**

```
<?php
declare(strict_types=1);
namespace App\Controller;
use Cake\Core\Configure;
use Cake\Http\Exception\ForbiddenException;
use Cake\Http\Exception\NotFoundException;
use Cake\Http\Response;
use Cake\View\Exception\MissingTemplateException;
class RedirectsController extends AppController {
   public function action1() {
   }
   public function action2(){
      echo "redirecting from action2";
      $this->setAction('action1');
   }
}

```

在**src/Template处创建一个****Redirects**目录，并在该目录下创建一个名为 action1.php 的**视图**文件。将以下代码复制到该文件中。

 ******src/模板/重定向/action1.php**

```
<h1>This is an example of how to redirect within controller.</h1>

```

通过访问以下 URL 来执行上述示例。

http://localhost/cakephp4/redirect-controller

### 输出

执行后，您将收到以下输出。

![控制器](img/c8cab87e4a9ead6e82267d62380a4540.png)

现在，访问以下 URL：http://localhost/cakephp4/redirect-controller2

上面的 URL 将为您提供以下输出。

![重定向](img/75f1240e9dd8298b61b3a12dff05f2d0.png)

## 加载模型

**在 CakePHP 中，可以使用loadModel()**方法加载模型。以下是**loadModel()**方法的语法 -

```
Cake\Controller\Controller::loadModel(string $modelClass, string $type)

```

上述函数有两个参数，如下 -

*   第一个参数是模型类的名称。

*   第二个参数是要加载的存储库的类型。

### 例子

如果您想在控制器中加载文章模型，则可以通过在控制器的操作中编写以下行来加载它。

```
$this->loadModel('Articles');

```****