# CakePHP - 查看元素

* * *

网页的某些部分在多个网页上重复，但位于不同的位置。CakePHP可以帮助我们重用这些重复的部分。这些可重用的部分称为**元素 - 帮助框、额外菜单**等。元素基本上是一个**迷你视图**。我们还可以在元素中传递变量。

```
Cake\View\View::element(string $elementPath, array $data, array $options =[]

```

上述函数有三个参数，如下 -

*   **第一个参数是/src/Template/element/**文件夹中模板文件的名称。

*   第二个参数是可供渲染视图使用的数据数组。

*   第三个参数用于选项数组。例如缓存。

在这 3 个参数中，第一个是强制性的，其余的是可选的。

## 例子

**在src/Template/element**目录中创建一个名为 helloworld.php 的元素文件**。**将以下代码复制到该文件中。

### src/模板/element/helloworld.php

```
<p>Hello World</p>

```

在**src/Template**处创建一个**Elems**文件夹，并在该目录下创建一个名为 index.php 的**视图**文件。将以下代码复制到该文件中。

 ****### src/模板/Elems/index.php

```
Element Example: <?php echo $this->element('helloworld'); ?>

```

**在config/routes.php**文件中进行更改，如以下程序所示。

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
   $builder->connect('/element-example',['controller'=>'Elems','action'=>'index']);
   $builder->fallbacks();
});

```

在src/Controller/ElemsController.php创建**ElemsController.php文件****。**将以下代码复制到控制器文件中。

### src/Controller/ElemsController.php

```
<?php
   namespace App\Controller;
   use App\Controller\AppController;
   class ElemsController extends AppController{
      public function index(){
      }
   }
?>

```

通过访问以下 URL http://localhost/cakephp4/element-example 来执行上述示例

## 输出

执行后，上面的 URL 将给出以下输出。

![元素示例](img/5cbd34be41530bdb2829919c721c60ee.png)****