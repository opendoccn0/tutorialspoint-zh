# Yii - AJAX 验证

* * *

用户名验证只能在服务器端完成，因为只有服务器才有所需的信息。在这种情况下，您可以使用基于 AJAX 的验证。

**步骤 1** - 要启用 AJAX 验证，请以这种方式修改**注册视图。**

```
<?php
   use yii\bootstrap\ActiveForm;
   use yii\bootstrap\Html;
?>

<div class = "row">
   <div class = "col-lg-5">  

      <?php $form = ActiveForm::begin(['id' => 'registration-form', 
         'enableAjaxValidation' => true]); ?>  
      <?= $form->field($model, 'username') ?>  
      <?= $form->field($model, 'password')->passwordInput() ?>  
      <?= $form->field($model, 'email')->input('email') ?>  
      <?= $form->field($model, 'country') ?>  
      <?= $form->field($model, 'city') ?>  
      <?= $form->field($model, 'phone') ?>  
      <div class = "form-group">             
         <?= Html::submitButton('Submit', ['class' => 'btn btn-primary', 
            'name' => 'registration-button']) ?>
      </div>

      <?php ActiveForm::end(); ?>  
   </div>
</div>

```

我们还应该准备服务器，以便它可以处理 AJAX 请求。

**步骤 2** - 以这种方式修改**SiteController**的**actionRegistration方法。**

 **```
public function actionRegistration() { 
   $model = new RegistrationForm(); 
   if (Yii::$app->request->isAjax && $model->load(Yii::$app->request>post())) { 
      Yii::$app->response->format = Response::FORMAT_JSON; 
      return ActiveForm::validate($model); 
   } 
   return $this->render('registration', ['model' => $model]); 
}

```

**步骤 3** - 现在，转到**http://localhost:8080/index.php?r=site/registration**，您会注意到表单验证是通过 AJAX 请求完成的。

![Ajax 请求](img/674ca1dbb4469c15b326b27193804614.png)**