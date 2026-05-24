# Yii - 控制器

* * *

控制器负责处理请求并生成响应。用户发出请求后，控制器将分析请求数据，将其传递给模型，然后将模型结果插入到视图中，并生成响应。

## 了解行动

控制器包括动作。它们是用户可以请求执行的基本单位。一个控制器可以有一个或多个动作。

让我们看一下基本应用程序模板的**SiteController -**

```
<?php 
   namespace app\controllers; 
   use Yii; 
   use yii\filters\AccessControl; 
   use yii\web\Controller; 
   use yii\filters\VerbFilter; 
   use app\models\LoginForm; 
   use app\models\ContactForm; 
   class SiteController extends Controller { 
      public function behaviors() { 
         return [ 
            'access' => [ 
               'class' => AccessControl::className(), 
               'only' => ['logout'], 
               'rules' => [ 
                  [ 
                     'actions' => ['logout'], 
                     'allow' => true, 
                     'roles' => ['@'], 
                  ], 
               ], 
            ], 
            'verbs' => [
               'class' => VerbFilter::className(), 
               'actions' => [ 
                  'logout' => ['post'], 
               ], 
            ], 
         ]; 
      } 
      public function actions() { 
         return [ 
            'error' => [ 
               'class' => 'yii\web\ErrorAction', 
            ], 
            'captcha' => [ 
               'class' => 'yii\captcha\CaptchaAction', 
               'fixedVerifyCode' => YII_ENV_TEST ? 'testme' : null, 
            ], 
         ]; 
      } 
      public function actionIndex() { 
         return $this->render('index'); 
      } 
      public function actionLogin() { 
         if (!\Yii::$app->user->isGuest) { 
            return $this->goHome(); 
         } 
         $model = new LoginForm(); 
         if ($model->load(Yii::$app->request->post()) && $model->login()) { 
            return $this->goBack(); 
         } 
         return $this->render('login', [ 
            'model' => $model, 
         ]); 
      }
      public function actionLogout() { 
         Yii::$app->user->logout();  
         return $this->goHome(); 
      } 
      public function actionContact() { 
         //load ContactForm model 
         $model = new ContactForm(); 
         //if there was a POST request, then try to load POST data into a model 
         if ($model->load(Yii::$app->request->post()) && $model>contact(Yii::$app->params
            ['adminEmail'])) { 
            Yii::$app->session->setFlash('contactFormSubmitted');  
            return $this->refresh(); 
         } 
         return $this->render('contact', [ 
            'model' => $model, 
         ]); 
      } 
      public function actionAbout() { 
         return $this->render('about'); 
      } 
      public function actionSpeak($message = "default message") { 
         return $this->render("speak",['message' => $message]); 
      } 
   } 
?>

```

使用 PHP 内置服务器运行基本应用程序模板，然后转到 Web 浏览器**http://localhost:8080/index.php?r=site/contact**。您将看到以下页面 -

![运行基本应用程序](img/c9c4676ed72ffc20c5875389f46862db.png)

当您打开此页面时，将执行**SiteController**的联系操作。该代码首先加载**ContactForm**模型。然后它渲染联系人视图并将模型传递到其中。

![联系表格型号](img/e09e6bf31773393cfe4fede94fc616d1.png)

如果您填写表格并单击提交按钮，您将看到以下内容 -

![提交表格](img/97b5c43b4d16eba35ceae7291f13f40f.png)

请注意，这次执行了以下代码 -

```
if ($model->load(Yii::$app->request->post()) && $model->contact(Yii::$app>params ['adminEmail'])) { 
   Yii::$app->session->setFlash('contactFormSubmitted'); 
   return $this->refresh(); 
} 

```

如果存在 POST 请求，我们会将 POST 数据分配给模型并尝试发送电子邮件。如果成功，我们会设置一条闪现消息，其中包含“感谢您与我们联系。我们会尽快回复您。” 并刷新页面。

## 了解路线

在上面的示例中，在 URL **http://localhost:8080/index.php?r=site/contact 中，**路由为**site/contact**。将执行**SiteController**中的联系操作 ( **actionContact** ) 。

 **路线由以下部分组成 -

*   **moduleID** - 如果控制器属于模块，则这部分路由存在。

*   **controllerID**（上例中的站点）- 一个唯一的字符串，用于在同一模块或应用程序内的所有控制器中标识控制器。

*   **actionID**（上例中的联系人）- 一个唯一的字符串，用于标识同一控制器内所有操作中的操作。

路由的格式为**controllerID/actionID**。如果控制器属于模块，则其格式如下：**moduleID/controllerID/actionID**。**