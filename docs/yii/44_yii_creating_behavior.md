# Yii - 创建Behave

* * *

假设我们想要创建一个Behave，该Behave将Behave所附加的组件的“name”属性大写。

**步骤 1** - 在组件文件夹内，使用以下代码创建一个名为**UppercaseBehavior.php的文件。**

```
<?php
   namespace app\components;
   use yii\base\Behavior;
   use yii\db\ActiveRecord;
   class UppercaseBehavior extends Behavior {
      public function events() {
         return [
            ActiveRecord::EVENT_BEFORE_VALIDATE => 'beforeValidate',
         ];
      }
      public function beforeValidate($event) {
         $this->owner->name = strtoupper($this->owner->name);
     }
   }
?>

```

在上面的代码中，我们创建了**UppercaseBehavior**，它在触发“beforeValidate”事件时将 name 属性大写。

**步骤 2** - 要将此Behave附加到**MyUser**模型，请以这种方式修改它。

```
<?php
   namespace app\models;
   use app\components\UppercaseBehavior;
   use Yii;
   /**
   * This is the model class for table "user".
   *
   * @property integer $id
   * @property string $name
   * @property string $email
   */
   class MyUser extends \yii\db\ActiveRecord {
      public function behaviors() {
         return [
            // anonymous behavior, behavior class name only
            UppercaseBehavior::className(),
         ];
      }
      /**
      * @inheritdoc
      */
      public static function tableName() {
         return 'user';
      }
      /**
      * @inheritdoc
      */
      public function rules() {
         return [
            [['name', 'email'], 'string', 'max' => 255]
         ];
      }
      /**
      * @inheritdoc
      */
      public function attributeLabels() {
         return [
            'id' => 'ID',
            'name' => 'Name',
            'email' => 'Email',
         ];
      }
   }
?>

```

现在，每当我们创建或更新用户时，其 name 属性都将是大写的。

**步骤 3** - 将**actionTestBehavior函数添加到****SiteController**中。

```
public function actionTestBehavior() {
   //creating a new user
   $model = new MyUser();
   $model->name = "John";
   $model->email = "john@gmail.com";
   if($model->save()){
      var_dump(MyUser::find()->asArray()->all());
   }
}

```

**步骤 4** -在地址栏中输入**http://localhost:8080/index.php?r=site/test-behavior**您将看到新创建的**MyUser模型的****name**属性为大写。

**![大写Behave](img/c51001d665529f8d6343d9b0e7930021.png)**