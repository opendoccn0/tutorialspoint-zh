# Yii - RESTful API 的实际应用

* * *

控制器类继承自**yii\rest\ActiveController**类，它实现了常见的 RESTful 操作。我们指定**$modelClass**属性，以便控制器知道使用哪个模型来操作数据。

**步骤 1** -在控制器文件夹中创建一个名为**UserController.php**的文件。

```
<?php
   namespace app\controllers;
   use yii\rest\ActiveController;
   class UserController extends ActiveController {
      public $modelClass = 'app\models\MyUser';
   }
?>

```

接下来，我们需要设置 urlManager 组件，以便可以使用有意义的 HTTP 动词和漂亮的 URL 来访问和操作用户数据。为了让 API 访问 JSON 数据，我们应该配置**请求**应用程序组件的 parsers 属性。

**步骤 2** - 以这种方式修改**config/web.php**文件 -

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
         'urlManager' => [
            'enablePrettyUrl' => true,
            'enableStrictParsing' => true,
            'showScriptName' => false,
            'rules' => [
               ['class' => 'yii\rest\UrlRule', 'controller' => 'user'],
            ],
         ],
         'request' => [
            'parsers' => [
               'application/json' => 'yii\web\JsonParser',
            ]
         ],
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

通过最少的努力，我们刚刚构建了一个用于访问用户数据的 RESTful API。API 包括 -

*   **GET /users** - 逐页列出所有用户

*   **HEAD /users** - 显示用户列表的概述信息

*   **POST /users** - 创建一个新用户

*   **GET /users/20** - 返回用户 20 的详细信息

*   **HEAD /users/20** - 显示用户 20 的概述信息

*   **PATCH /users/ 20 和 PUT /users/20** - 更新用户 20

*   **DELETE /users/20** - 删除用户 20

*   **选项 /users** - 显示有关端点 /users 支持的动词

*   **选项 /users/20** - 显示有关端点 /users/20 支持的动词

注意，Yii 自动将控制器名称复数化。

**步骤 3** - 现在，打开 Postman，输入**http://localhost:8080/users**，然后单击“发送”。您将看到以下内容。

![打开邮递员](img/36d46d72cc4a21bc17bb0ce477f05d76.png)

**步骤 4** - 要创建新用户，请将请求类型更改为 POST，添加两个正文参数：姓名和电子邮件，然后单击“发送”。

![创建新用户](img/687eb7583affcd357173e101de677cbb.png)

**步骤 5** - 您可以使用**fields**参数来指定结果中应包含哪些字段。例如，URL **http://localhost:8080/users?fields=id** , name 将仅返回**id**和**name**字段，如以下屏幕截图所示。

![使用字段](img/0eff3000e88b9ed34dbb62e41e6ae56e.png)