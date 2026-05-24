# Yii - HTTP 请求

* * *

**请求由yii\web\Request**对象表示，它提供有关 HTTP 标头、请求参数、cookie 等的信息。

**get()**和**post()**方法返回请求组件的请求参数。

**示例**-

```
$req = Yii::$app->request;
   /*
   * $get = $_GET;
   */
   $get = $req->get();

   /*
   * if(isset($_GET['id'])) {
   *     $id = $_GET['id'];
   * } else {
   *     $id = null;
   * }
   */
   $id = $req->get('id');

   /*
   * if(isset($_GET['id'])) {
   *     $id = $_GET['id'];
   * } else {
   *     $id = 1;
   * }
   */
   $id = $req->get('id', 1);

   /*
   * $post = $_POST;
	*/
   $post = $req->post();

   /*
   * if(isset($_POST['name'])) {       
   *     $name = $_POST['name'];          
   * } else {
   *     $name = null;
   * }
   */
   $name = $req->post('name');

   /*
   * if(isset($_POST['name'])) {
   *     $name = $_POST['name'];
   * } else {
   *     $name = '';
   * }
   */
   $name = $req->post('name', '');

```

**步骤 1** - 将**actionTestGet**函数添加到基本应用程序模板的**SiteController中。**

```
public function actionTestGet() {
   var_dump(Yii::$app->request->get());
}

```

**步骤 2** - 现在转到**http://localhost:8080/index.php?r=site/testget&id=1&name=tutorialspoint&message=welcome**，您将看到以下内容。

![actionTest获取函数输出](img/e76713806a65df4103d00d6d171c0ea4.png)

要检索其他请求方法（PATCH、DELETE 等）的参数，请使用**yii\web\Request::getBodyParam()**方法。

要获取当前请求的 HTTP 方法，请使用**Yii::$app→request→method**属性。

**步骤 3** - 修改**actionTestGet**函数，如以下代码所示。

```
public function actionTestGet() {
   $req = Yii::$app->request;
   if ($req->isAjax) {
      echo "the request is AJAX";
   }
   if ($req->isGet) {
      echo "the request is GET";
   }
   if ($req->isPost) {
      echo "the request is POST";
   }
   if ($req->isPut) {
      echo "the request is PUT";
   }
}

```

**步骤 4** - 转到**http://localhost:8080/index.php?r=site/test-get**。您将看到以下内容。

![获取请求](img/ea6b53918761a023c7d14864761e5d94.png)

请求组件提供了许多属性来检查所请求的 URL。

**步骤 5** - 修改**actionTestGet**函数如下。

```
public function actionTestGet() {
   //the URL without the host
   var_dump(Yii::$app->request->url);

   //the whole URL including the host path
   var_dump(Yii::$app->request->absoluteUrl);

   //the host of the URL
   var_dump(Yii::$app->request->hostInfo);

   //the part after the entry script and before the question mark
   var_dump(Yii::$app->request->pathInfo);

   //the part after the question mark
   var_dump(Yii::$app->request->queryString);

   //the part after the host and before the entry script
   var_dump(Yii::$app->request->baseUrl);

   //the URL without path info and query string
   var_dump(Yii::$app->request->scriptUrl);

   //the host name in the URL
   var_dump(Yii::$app->request->serverName);

   //the port used by the web server
   var_dump(Yii::$app->request->serverPort);
}

```

**步骤 6** - 在网络浏览器的地址栏中输入**http://localhost:8080/index.php?r=site/testget&id=1&name=tutorialspoint&message=welcome**，您将看到以下内容。

![修改 Actiontestget 函数输出](img/05b04924ec0b8c10d867b78015f3081d.png)

**步骤 7** - 要获取 HTTP 标头信息，您可以使用**yii\web\Request::$headers**属性。这样修改**actionTestGet函数。**

```
public function actionTestGet() { 
   var_dump(Yii::$app->request->headers); 
}

```

**步骤 8** - 如果您访问 URL **http://localhost:8080/index.php?r=site/testget&id=1&name=tutorialspoint&message=welcome**，您将看到如下代码所示的输出。

![修改后的 Actiontestget 函数输出](img/000f3d34bc069991a4ab80ded079e1a8.png)

要获取客户端计算机的主机名和 IP 地址，请使用**userHost**和**userIP**属性。

**步骤 9** -以这种方式修改**actionTestGet函数。**

```
public function actionTestGet() {
   var_dump(Yii::$app->request->userHost);
   var_dump(Yii::$app->request->userIP);
}

```

**步骤 10** - 转到地址**http://localhost:8080/index.php?r=site/test-get**，您会看到以下屏幕。

![actionTestGet 函数输出屏幕](img/2967035acd537db431428c482eafa75b.png)