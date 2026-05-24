# Yii - URL 路由

* * *

要更改应用程序的默认路由，您应该配置**defaultRoute**属性。

**步骤 1** -按以下方式修改**config/web.php文件。**

```
<?php
   $params = require(__DIR__ . '/params.php');
   $config = [
      'id' => 'basic',
      'basePath' => dirname(__DIR__),
      'bootstrap' => ['log'],
      'defaultRoute' => 'site/contact',
      'components' => [
         //other code
?>

```

**步骤 2** - 访问**http://localhost:8080/index.php**。您将看到默认的**联系**页面。

![联系页面](img/775f17f01b72c1f38ef0377d1dd68a0b.png)

要将应用程序暂时置于维护模式，您应该配置**yii\web\Application::$catchAll**属性。

**步骤 3** - 将以下函数添加到 SiteController**中**。

```
public function actionMaintenance() {
   echo "<h1>Maintenance</h1>";
}

```

**步骤 4** - 然后，按以下方式修改**config/web.php文件。**

```
<?php
   $params = require(__DIR__ . '/params.php');
   $config = [
      'id' => 'basic',
      'basePath' => dirname(__DIR__),
      'bootstrap' => ['log'],
      'catchAll' => ['site/maintenance'],
      'components' => [
         //OTHER CODE

```

**步骤 5** - 现在输入您的应用程序的任意 URL，您将看到以下内容。

![维护](img/df7d8798ad5d24ac27d2e937be3e1b60.png)

## 创建 URL

要创建各种类型的 URL，您可以使用**yii\helpers\Url::to()**辅助方法。以下示例假设使用默认 URL 格式。

**步骤 1** - 将**actionRoutes()**方法添加到**SiteController**。

```
public function actionRoutes() {
   return $this->render('routes');
}

```

此方法只是渲染**路线**视图。

**步骤 2** - 在views/site目录中，使用以下代码创建一个名为**routes.php的文件。**

```
<?php
   use yii\helpers\Url;
?>

<h4>
   <b>Url::to(['post/index']):</b>
   <?php
      // creates a URL to a route: /index.php?r = post/index
      echo Url::to(['post/index']);
   ?>
</h4>

<h4>
   <b>Url::to(['post/view', 'id' => 100]):</b>
   <?php
      // creates a URL to a route with parameters: /index.php?r = post/view&id=100
      echo Url::to(['post/view', 'id' => 100]);
   ?>
</h4>

<h4>
   <b>Url::to(['post/view', 'id' => 100, '#' => 'content']):</b>
   <?php
      // creates an anchored URL: /index.php?r = post/view&id=100#content
      echo Url::to(['post/view', 'id' => 100, '#' => 'content']);
   ?>
</h4>

<h4>
   <b>Url::to(['post/index'], true):</b>
   <?php
      // creates an absolute URL: http://www.example.com/index.php?r=post/index
      echo Url::to(['post/index'], true);
   ?>
</h4>

<h4>
   <b>Url::to(['post/index'], 'https'):</b>
   <?php
      // creates an absolute URL using the https scheme: https://www.example.com/index.php?r=post/index
      echo Url::to(['post/index'], 'https');
   ?>
</h4>

```

**步骤 3** - 输入**http://localhost:8080/index.php?r=site/routes**，您将看到**to()**函数的一些用法。

![发挥作用](img/553dd4af2c5507837fbe2e118ed74c0c.png)

根据以下规则，传递给**yii\helpers\Url::to()**方法的路由可以是相对的或绝对的 -

*   如果路由为空，则将使用当前请求的路由。

*   如果路由没有前导斜杠，则认为是相对于当前模块的路由。

*   如果路由不包含斜杠，则认为是当前控制器的动作ID。

yii **\helpers\Url**帮助器类还提供了一些有用的方法。

**步骤 4** - 修改**路由**视图，如以下代码所示。

```
<?php
   use yii\helpers\Url;
?>

<h4>
   <b>Url::home():</b>
   <?php
      // home page URL: /index.php?r=site/index
      echo Url::home();
   ?>
</h4>

<h4>
   <b>Url::base():</b>
   <?php
      // the base URL, useful if the application is deployed in a sub-folder of the Web root
      echo Url::base();
   ?>
</h4>

<h4>
   <b>Url::canonical():</b>
   <?php
      // the canonical URL of the currently requested URL
      // see https://en.wikipedia.org/wiki/Canonical_link_element
      echo Url::canonical();
   ?>
</h4>

<h4>
   <b>Url::previous():</b>
   <?php
      // remember the currently requested URL and retrieve it back in later requests
      Url::remember();
      echo Url::previous();
   ?>
</h4>

```

**步骤 5** - 如果您在 Web 浏览器中输入地址**http://localhost:8080/index.php?r=site/routes ，您将看到以下内容。**

![修改后的路线查看输出](img/60450a3652d76e4e6d88dfbe8f685394.png)