# Yii - 使用控制器

* * *

Web 应用程序中的控制器应该从**yii\web\Controller**或其子类扩展。在控制台应用程序中，它们应该从 yii\console\Controller 或其子类扩展。

**让我们在控制器**文件夹中创建一个示例控制器。

**步骤 1** - 在**Controllers**文件夹中，使用以下代码创建一个名为**ExampleController.php**的文件。

```
<?php 
   namespace app\controllers; 
   use yii\web\Controller; 
   class ExampleController extends Controller { 
      public function actionIndex() { 
         $message = "index action of the ExampleController"; 
         return $this->render("example",[ 
            'message' => $message 
         ]); 
      } 
   } 
?>

```

**步骤 2 - 在****views/example**文件夹中创建一个示例视图。在该文件夹中，使用以下代码创建一个名为**example.php**的文件。

```
<?php 
   echo $message; 
?>

```

每个应用程序都有一个默认控制器。对于 Web 应用程序，站点是控制器，而对于控制台应用程序，站点是帮助。因此，当打开**http://localhost:8080/index.php URL 时，站点控制器将处理该请求。**您可以在应用程序配置中更改默认控制器。

考虑给定的代码 -

```
'defaultRoute' => 'main'

```

**步骤 3** - 将上述代码添加到以下**config/web.php**。

```
<?php 
   $params = require(__DIR__ . '/params.php'); 
   $config = [ 
      'id' => 'basic', 
      'basePath' => dirname(__DIR__), 
      'bootstrap' => ['log'], 
      'components' => [ 
         'request' => [ 
            // !!! insert a secret key in the following (if it is empty) - this is
               //required by cookie validation 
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
         'mailer' => [ 
            'class' => 'yii\swiftmailer\Mailer', 
            // send all mails to a file by default. You have to set 
            // 'useFileTransport' to false and configure a transport 
            // for the mailer to send real emails. 
            'useFileTransport' => true, 
         ], 
         'log' => [ 
            'traceLevel' => YII_DEBUG ? 3 : 0, 
            'targets' => [ 
               [ 
                  'class' => 'yii\log\FileTarget',
                  'levels' => ['error', 'warning'], 
               ], 
            ], 
         ], 
         'db' => require(__DIR__ . '/db.php'), 
      ], 
      //changing the default controller 
      'defaultRoute' => 'example', 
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

**步骤 4** -在 Web 浏览器的地址栏中输入**http://localhost:8080/index.php ，您将看到默认控制器是示例控制器。**

![控制器示例](img/a94155b691282ec00b50840121a18bba.png)

**注**- 控制器 ID 应包含小写英文字母、数字、正斜杠、连字符和下划线。

要将控制器 ID 转换为控制器类名称，您应该执行以下操作 -

*   取出所有用连字符分隔的单词的第一个字母，并将其转换为大写。
*   删除连字符。
*   将正斜杠替换为反斜杠。
*   添加控制器后缀。
*   添加控制器命名空间。

### 例子

*   页面变为**app\controllers\PageController**。

*   post-article 变为**app\controllers\PostArticleController**。

*   user/post-article 变为**app\controllers\user\PostArticleController**。

*   userBlogs/post-article 变为**app\controllers\userBlogs\PostArticleController**。