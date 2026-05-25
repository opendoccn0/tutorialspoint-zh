# CakePHP - 分页

如果我们想要显示一组巨大的数据，我们可以使用分页，这个功能在 cake php 4 中可用，非常容易使用。

我们有一个标题为“文章”的表格，其中包含以下数据 -

![选项](img/bb528bbfdaacf368613725f8da2aceb9.png)

让我们使用分页以页面的形式显示数据，而不是将它们全部显示在一起。

## 例子

在 `config/routes.php` 文件中进行更改，如以下程序所示。

### 配置/routes.php

```php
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
   $builder->connect('posts',['controller'=>'Posts','action'=>'index']);
   $builder->fallbacks();
});
```

在 `src/Controller/PostsController.php` 创建 `PostsController.php` 文件。将以下代码复制到控制器文件中。如果已经创建，请忽略。

### src/Controller/PostsController.php

```php
<?php
   namespace App\Controller;
   use App\Controller\AppController;
   class PostsController extends AppController {
      public function index(){
         $this->loadModel('articles');
         $articles = $this->articles->find('all')->order(['articles.id ASC']);
         $this->set('articles', $this->paginate($articles, ['limit'=> '3']));
      }
   }
?>
```

文章表中的数据是使用 -

```php
$this->loadModel('articles');
$articles = $this->articles->find('all')->order(['articles.id ASC']);
```

要应用分页，我们将显示每条记录 3 个数据，操作如下 -

```php
$this->set('articles', $this->paginate($articles, ['limit'=> '3']));
```

这足以激活 `articles` 表上的分页。

在 `src/Template` 处创建一个 `Posts` 目录，并在该目录下创建一个名为 `index.php` 的视图文件。将以下代码复制到该文件中。

### src/模板/帖子/index.php

```php
<div>
<?php foreach ($articles as $key=>$article) {?>
<a href="#">
   <div>
   <p><?= $article->title ?> </p>
   <p><?= $article->details ?></p>
   </div>
</a>
<br/>
<?php
}
?>
<ul class="pagination">
<?= $this->Paginator->prev("<<") ?>
<?= $this->Paginator->numbers() ?>
<?= $this->Paginator->next(">>") ?>
</ul>
</div>
```

页面列表的分页如下 -

```php
<ul class="pagination">
<?= $this->Paginator->prev("<<") ?>
<?= $this->Paginator->numbers() ?>
<?= $this->Paginator->next(">>") ?>
</ul>
```

通过访问以下 URL 来执行上述示例 -

`http://localhost/cakephp4/posts`

## 输出

当您运行代码时，您将看到以下输出 -

![文章](img/d1949a453ef27476b385ffde7bdc089c.png)

单击下面的数字，切换到下一页，或使用下一页或上一页按钮。

### 例如

![第1条](img/ae15c2acb9317861f19cbf21b41265b8.png)

您将看到 `page=2` 被附加到浏览器中的页面 url 中。