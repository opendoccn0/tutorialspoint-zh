# Yii - 视图

* * *

视图负责向最终用户呈现数据。在 Web 应用程序中，**视图**只是包含 HTML 和 PHP 代码的 PHP 脚本文件。

## 创建视图

**步骤 1** - 让我们看一下基本应用程序模板的**“关于”视图。**

```
<?php
   /* @var $this yii\web\View */
   use yii\helpers\Html;
   $this->title = 'About';
   $this->params['breadcrumbs'][] = $this->title;
?>
<div class="site-about">
   <h1><?= Html::encode($this->title) ?></h1>
   <p>
      This is the About page. You may modify the following file to customize its content:
   </p>
   <code><?= __FILE__ ?></code>
</div>

```

$ **this**变量指的是管理和呈现此视图模板的视图组件。

这就是**“关于”**页面的样子 -

![关于页面](img/e0e11ed33819821f2f476b18817514d2.png)

为了避免 XSS 攻击，对来自最终用户的数据进行编码和/或过滤非常重要。**您应该始终通过调用yii\helpers\Html::encode()**对纯文本进行编码，并通过调用**yii\helpers\HtmlPurifier 对**HTML 内容进行编码。

**步骤 2** -按以下方式修改**“关于”视图。**

```
<?php
   /* @var $this yii\web\View */
   use yii\helpers\Html;
   use yii\helpers\HtmlPurifier;
   $this->title = 'About';
   $this->params['breadcrumbs'][] = $this->title;
?>
<div class="site-about">
   <h1><?= Html::encode($this->title) ?></h1>
   <p>
      This is the About page. You may modify the following file to customize its content:
   </p>
   <p>
      <?= Html::encode("<script>alert('alert!');</script><h1>ENCODE EXAMPLE</h1>>") ?>
   </p>
   <p>
      <?= HtmlPurifier::process("<script>alert('alert!');</script><h1> HtmlPurifier EXAMPLE</h1>") ?>
   </p>
   <code><?= __FILE__ ?></code>
</div>

```

**步骤 3** - 现在输入**http://localhost:8080/index.php?r=site/about**。您将看到以下屏幕。

![关于视图](img/9ee876e0793548550899bc89c4dbdeeb.png)

**请注意， Html::encode()**函数内的 javascript 代码显示为纯文本。**HtmlPurifier::process()**调用也是如此。仅显示 h1 标签。

视图遵循这些约定 -

*   由控制器呈现的视图应放入**@app/views/controllerID**文件夹中。

*   在小部件中呈现的视图应放入**widgetPath/views 文件夹**中。

**要在控制器中**渲染视图，您可以使用以下方法 -

*   **render()** - 渲染视图并应用布局。

*   **renderPartial()** - 渲染没有布局的视图。

*   **renderAjax()** - 渲染没有布局的视图，但注入所有注册的 js 和 css 文件。

*   **renderFile()** - 在给定文件路径或别名中渲染视图。

*   **renderContent()** - 渲染静态字符串并应用布局。

**要在另一个视图中**渲染一个视图，您可以使用以下方法 -

*   **render()** - 渲染视图。

*   **renderAjax()** - 渲染没有布局的视图，但注入所有注册的 js 和 css 文件。

*   **renderFile()** - 在给定文件路径或别名中渲染视图。

**步骤 4** - 在views/site文件夹中，创建两个视图文件：**_part1.php 和 _part2.php**。

**_part1.php** -

```
<h1>PART 1</h1>

```

**_part2.php** -

```
<h1>PART 2</h1>

```

**步骤 5 - 最后，在****“关于”**视图中渲染这两个新创建的视图。

```
<?php
   /* @var $this yii\web\View */
   use yii\helpers\Html;
   $this->title = 'About';
   $this->params['breadcrumbs'][] = $this->title;
?>
<div class="site-about">
   <h1><?= Html::encode($this->title) ?></h1>
   <p>
      This is the About page. You may modify the following file to customize its content:
   </p>
   <?= $this->render("_part1") ?>
   <?= $this->render("_part2") ?>
   <code><?= __FILE__ ?></code>
</div>

```

您将看到以下输出 -

![创建视图文件](img/94ffdb0c17b330e01ec0bda73f7a4f1c.png)

渲染视图时，您可以使用视图名称或视图文件路径/别名来定义视图。视图名称通过以下方式解析 -

*   视图名称可以省略扩展名。例如，about 视图对应about.php 文件。

*   如果视图名称以“/”开头，那么如果当前活动模块是forum，并且视图名称是comment/post，则路径将为@app/modules/forum/views/comment/post。如果没有活动模块，路径将为@app/views/comment/post。

*   如果视图名称以“//”开头，则对应的路径为@app/views/ViewName。例如，//site/contact 对应于@app/views/site/contact.php。

*   如果视图名称是 contact，上下文控制器是 SiteController，则路径将为 @app/views/site/contact.php。

*   如果价格视图在商品视图中呈现，则价格将解析为@app/views/invoice/price.php（如果在@app/views/invoice/goods.php 中呈现）。

## 访问视图中的数据

要访问视图中的数据，您应该将数据作为第二个参数传递给视图渲染方法。

**步骤 1** - 修改**SiteController**的**actionAbout**。

 **```
public function actionAbout() {
   $email = "admin@support.com";
   $phone = "+78007898100";
   return $this->render('about',[
      'email' => $email,
      'phone' => $phone
   ]);
}

```

在上面给出的代码中，我们传递两个变量**$email**和**$phone以在****“关于”**视图中呈现。

**步骤 2** - 更改关于视图代码。

```
<?php
   /* @var $this yii\web\View */
   use yii\helpers\Html;
   $this->title = 'About';
   $this->params['breadcrumbs'][] = $this->title;
?>
<div class = "site-about">
   <h1><?= Html::encode($this->title) ?></h1>
   <p>
      This is the About page. You may modify the following file to customize its content:
   </p>
   <p>
      <b>email:</b> <?= $email ?>
   </p>
   <p>
      <b>phone:</b> <?= $phone ?>
   </p>
   <code><?= __FILE__ ?></code>
</div>

```

**我们刚刚添加了从SiteController**收到的两个变量。

**步骤 3** -在网络浏览器中输入 URL **http://localhost:8080/index.php?r=site/about ，您将看到以下内容。**

![更改关于查看代码](img/3e78e932e413d7876e72bb5e2539cc59.png)**