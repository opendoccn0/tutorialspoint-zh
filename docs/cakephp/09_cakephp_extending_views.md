# CakePHP - 扩展视图

* * *

很多时候，我们在制作网页时，希望在其他页面中重复页面的某些部分。CakePHP 具有这样的功能，可以通过它在另一个视图中扩展视图，为此，我们不需要再次重复代码。

extend **()**方法用于扩展**View**文件中的视图。该方法采用一个参数，即带有路径的视图文件的名称。提供视图文件名称时请勿使用扩展名 .ctp。

## 例子

在 config/routes.php 文件中进行更改，如以下程序所示。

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
   $builder->connect('extend',['controller'=>'Extends','action'=>'index']);
   $builder->fallbacks();
});

```

在src/Controller/ExtendsController.php创建一个**ExtendsController.php文件****。**将以下代码复制到控制器文件中。

### src/Controller/ExtendsController.php

```
<?php
   namespace App\Controller;
   use App\Controller\AppController;
   class ExtendsController extends AppController{
      public function index(){
      }
   }
?>

```

在**src/Template处创建一个****Extends**目录，并在该文件夹下创建一个名为 header.php 的**视图**文件。将以下代码复制到该文件中。

 ****### src/模板/扩展/header.php

```
<div align="center">
   <h1>Common Header</h1>
</div>
<?= $this->fetch('content') ?>

```

在**Extends**目录下创建另一个名为 index.php 的**视图****。**将以下代码复制到该文件中。在这里，我们扩展了上面的视图**header.php。**

 ******### src/模板/扩展/index.php

```
<?php $this->extend('header'); ?>
This is an example of extending view.

```

通过访问以下 URL http://localhost/cakephp4/extend 来执行上述示例

## 输出

执行后，您将收到以下输出。

![通用标头](img/3ed47529f3fa5bc0172d4f96ec18d0eb.png)**********