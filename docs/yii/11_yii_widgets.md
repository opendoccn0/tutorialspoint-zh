# Yii - 小部件

* * *

小部件是可重用的客户端代码，其中包含 HTML、CSS 和 JS。该代码包含最少的逻辑，并包装在**yii\base\Widget**对象中。我们可以轻松地在任何视图中插入并应用该对象。

**步骤 1** - 要查看正在运行的小部件，请使用以下代码在**SiteController中创建一个****actionTestWidget**函数。

 **```
public function actionTestWidget() { 
   return $this->render('testwidget'); 
}

```

在上面的例子中，我们只是返回了一个名为**“testwidget”的****视图**。

 ****步骤2** - 现在，在views/site文件夹中，创建一个名为**testwidget.php的视图文件。**

```
<?php 
   use yii\bootstrap\Progress; 
?> 
<?= Progress::widget(['percent' => 60, 'label' => 'Progress 60%']) ?>

```

**步骤 3** - 如果您访问**http://localhost:8080/index.php?r=site/test-widget，**您将看到进度条小部件。

![进度条](img/d1b9a7dee036a5e887d0f3fe22a13642.png)

## 使用小部件

**要在View**中使用小部件，您应该调用**yii\base\Widget::widget()**函数。该函数采用一个配置数组来初始化小部件。在前面的示例中，我们插入了一个进度条，其中包含配置对象的百分比和标记参数。

有些小部件会占用一块内容。它应该包含在**yii\base\Widget::begin()**和 **yii\base\Widget::end()**函数之间。例如，以下小部件显示联系表单 -

```
<?php $form = ActiveForm::begin(['id' => 'contact-form']); ?> 
   <?= $form->field($model, 'name') ?> 
   <?= $form->field($model, 'email') ?> 
   <?= $form->field($model, 'subject') ?> 
   <?= $form->field($model, 'body')->textArea(['rows' => 6]) ?> 
   <?= $form->field($model, 'verifyCode')->widget(Captcha::className(), [ 
      'template' =>
         '<div class="row">
            <div class = "col-lg-3">{image}</div>
            <div class = "col-lg-6">{input}</div>
         </div>', 
   ]) ?> 
   <div class = "form-group"> 
      <?= Html::submitButton('Submit', ['class' => 'btn btn-primary',
         'name' => 'contact-button']) ?> 
   </div> 
<?php ActiveForm::end(); ?> 

```

## 创建小部件

要创建小部件，您应该从**yii\base\Widget**扩展。然后你应该重写**yii\base\Widget::init()**和**yii\base\Widget::run()**函数。run **()**函数应该返回渲染结果。init **()**函数应该规范小部件属性。

**步骤 1** - 在项目根目录中创建一个组件文件夹。在该文件夹中，使用以下代码创建一个名为**FirstWidget.php**的文件。

```
<?php 
   namespace app\components; 
   use yii\base\Widget; 
   class FirstWidget extends Widget { 
      public $mes; 
      public function init() { 
         parent::init(); 
         if ($this->mes === null) { 
            $this->mes = 'First Widget'; 
         } 
      }  
      public function run() { 
         return "<h1>$this->mes</h1>"; 
      } 
   } 
?>

```

**步骤 2** -按以下方式**修改****testwidget**视图。

```
<?php 
   use app\components\FirstWidget; 
?> 
<?= FirstWidget∷widget() ?>

```

**步骤 3** - 转到**http://localhost:8080/index.php?r=site/test-widget**。您将看到以下内容。

![第一个小部件](img/daabd7f0df63f1f5d57166a42b248265.png)

**步骤 4 - 要包含****begin()**和**end()**调用之间的内容，您应该修改**FirstWidget.php**文件。

```
<?php
   namespace app\components;
   use yii\base\Widget;
   class FirstWidget extends Widget {
      public function init() {
         parent::init();
         ob_start();
      }
      public function run() {
         $content = ob_get_clean();
         return "<h1>$content</h1>";
      }
   }
?> 

```

**步骤 5** - 现在 h1 标签将包围所有内容。请注意，我们使用**ob_start()**函数来缓冲输出。修改 testwidget 视图，如以下代码所示。

```
<?php
   use app\components\FirstWidget;
?>
<?php FirstWidget::begin(); ?>
   First Widget in H1
<?php FirstWidget::end(); ?>

```

您将看到以下输出 -

![H1 中的第一个小部件](img/48a9c07b011d20cb86b8360d32966b77.png)

## 要点

小部件应该 -

*   按照 MVC 模式创建。您应该将表示层保留在视图中，并将逻辑保留在小部件类中。

*   设计为独立的。最终开发人员应该能够将其设计成视图。****