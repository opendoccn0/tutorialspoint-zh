# Yii - 列表视图小部件

* * *

ListView 小部件使用数据提供程序来显示数据。每个模型都使用指定的视图文件进行渲染。

**步骤 1** - 以这种方式修改**actionDataWidget()方法。**

```
public function actionDataWidget() {
   $dataProvider = new ActiveDataProvider([
      'query' => MyUser::find(),
      'pagination' => [
         'pageSize' => 20,
      ],
   ]);
   return $this->render('datawidget', [
      'dataProvider' => $dataProvider
   ]);
}

```

在上面的代码中，我们创建一个数据提供程序并将其传递给 datawidget 视图。

**步骤 2** - 以这种方式修改 datawidget 视图文件。

```
<?php
   use yii\widgets\ListView;
   echo ListView::widget([
      'dataProvider' => $dataProvider,
      'itemView' => '_user',
   ]);
?>

```

我们渲染 ListView 小部件。*每个模型都在_user*视图中呈现。

**步骤 3** -在**views/site文件夹中创建一个名为****_user.php**的文件。

 **```
<?php
   use yii\helpers\Html;
   use yii\helpers\HtmlPurifier;
?>
<div class = "user">
   <?= $model->id ?>
   <?= Html::encode($model->name) ?>
   <?= HtmlPurifier::process($model->email) ?>
</div>

```

**步骤 4** - 在网络浏览器的地址栏中输入**http://localhost:8080/index.php?r=site/data-widget**，您将看到以下内容。

![ListView 小部件示例输出](img/5de750ba9b9a8f56c60a9065806eae52.png)**