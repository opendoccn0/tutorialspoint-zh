# Yii - 错误处理

* * *

Yii 包含一个内置的错误处理程序。Yii 错误处理程序执行以下操作 -

*   将所有非致命 PHP 错误转换为可捕获的异常。
*   显示所有错误和异常以及详细的调用堆栈。
*   支持不同的错误格式。
*   支持使用控制器操作来显示错误。

要禁用错误处理程序，您应该在入口脚本中将 YII_ENABLE_ERROR_HANDLER 常量定义为 false。错误处理程序被注册为应用程序组件。

**步骤 1** - 您可以按以下方式配置它。

```
return [
   'components' => [
      'errorHandler' => [
         'maxSourceLines' => 10,
      ],
   ],
];

```

上面的配置将要显示的源代码行数设置为 10。错误处理程序将所有非致命 PHP 错误转换为可捕获的异常。

**步骤 2 - 将名为****actionShowError()**的新函数添加到 SiteController。

```
public function actionShowError() {
   try {
      5/0;
   } catch (ErrorException $e) {
      Yii::warning("Ooops...division by zero.");
   }
   // execution continues...
}

```

**步骤 3** - 转到 URL **http://localhost:8080/index.php?r=site/show-error**。您将看到一条警告消息。

![添加actionShowError方法](img/28e36810132cc73a75b4aa34f20a0edf.png)

如果你想向用户表明他的请求无效，你可以抛出**yii\web\NotFoundHttpException**。

**步骤 4** - 修改**actionShowError()**函数。

```
public function actionShowError() {
   throw new NotFoundHttpException("Something unexpected happened");
}

```

**步骤 5** -在地址栏中输入地址**http://localhost:8080/index.php?r=site/show-error 。**您将看到以下 HTTP 错误。

![修改actionShowError方法](img/96f86bfe53ca240d3b48cafb088895ad.png)

当 YII_DEBUG 常量为 true 时，错误处理程序将显示错误以及详细的调用堆栈。当常量为 false 时，仅显示错误消息。默认情况下，错误处理程序使用这些视图显示错误 -

*   **@yii/views/errorHandler/exception.php** - 当错误应该与调用堆栈信息一起显示时使用视图文件。

*   **@yii/views/errorHandler/error.php** - 当应该在没有调用堆栈信息的情况下显示错误时使用视图文件。

您可以使用专用的错误操作来自定义错误显示。

**步骤 6** - 修改**config/web.php**文件中的**errorHandler**应用程序组件。

 **```
<?php
   $params = require(__DIR__ . '/params.php');
   $config = [
      'id' => 'basic',
      'basePath' => dirname(__DIR__),
      'bootstrap' => ['log'],
      'components' => [
         'request' => [
            // !!! insert a secret key in the following (if it is empty) - this
               //is required by cookie validation
            'cookieValidationKey' => 'ymoaYrebZHa8gURuolioHGlK8fLXCKjO',
         ],
         'cache' => [
            'class' => 'yii\caching\FileCache',
         ],
         'user' => [
            'identityClass' => 'app\models\User',
            'enableAutoLogin' => true,
         ],
         'errorHandler' => [
            'errorAction' => 'site/error',
         ],
         //other components...
            'db' => require(__DIR__ . '/db.php'),
      ],
      'modules' => [
         'hello' => [
            'class' => 'app\modules\hello\Hello',
         ],
      ],
      'params' => $params,
   ];
   if (YII_ENV_DEV) {
      // configuration adjustments for 'dev' environment
      $config['bootstrap'][] = 'debug';
      $config['modules']['debug'] = [
         'class' => 'yii\debug\Module',
      ];
      $config['bootstrap'][] = 'gii';
      $config['modules']['gii'] = [
         'class' => 'yii\gii\Module',
      ];
   }
   return $config;
?>

```

上面的配置定义了当需要在没有调用堆栈的情况下显示错误时，将执行**site/error操作。**

**步骤 7** - 修改SiteController 的**actions()方法。**

```
public function actions() {
   return [
      'error' => [
         'class' => 'yii\web\ErrorAction',
      ],
   ];
}

```

上面的代码定义了，当发生**错误**时，将渲染错误视图。

**步骤 8** -在views/site目录下创建一个名为**error.php**的文件。

```
<?php
   /* @var $this yii\web\View */
   /* @var $name string */
   /* @var $message string */
   /* @var $exception Exception */
   use yii\helpers\Html;
   $this->title = $name;
?>

<div class = "site-error">
   <h2>customized error</h2>
   <h1><?= Html::encode($this->title) ?></h1>

   <div class = "alert alert-danger">
      <?= nl2br(Html::encode($message)) ?>
   </div>

   <p>
      The above error occurred while the Web server was processing your request.
   </p>

   <p>
      Please contact us if you think this is a server error. Thank you.
   </p>
</div>

```

**步骤 9** - 转到地址**http://localhost:8080/index.php?r=site/show-error**，您将看到自定义的错误视图。

![错误页面](img/77feddaf62699bf62fb207bcfb4109d5.png)**