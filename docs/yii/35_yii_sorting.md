# Yii - 排序

* * *

当显示大量数据时，我们经常需要对数据进行排序。Yii 使用**yii\data\Sort 对象**来表示排序模式。

为了显示排序的实际效果，我们需要数据。

## 准备数据库

**步骤 1** - 创建一个新数据库。数据库可以通过以下两种方式准备。

*   在终端中运行*mysql -u root –p*

*   *通过CREATE DATABASE helloworld CHARACTER SET utf8 COLLATE utf8_general_ci;*创建一个新数据库；

 ***步骤 2 - 在****config/db.php**文件中配置数据库连接。以下配置适用于当前使用的系统。

```
<?php
   return [
      'class' => 'yii\db\Connection',
      'dsn' => 'mysql:host=localhost;dbname=helloworld',
      'username' => 'vladimir',
      'password' => '12345',
      'charset' => 'utf8',
   ];
?>

```

**步骤 3** - 在根文件夹内**运行 ./yii migrate/create test_table**。该命令将创建一个数据库迁移来管理我们的数据库。迁移文件应出现在项目根目录的**迁移文件夹中。**

**步骤 4** -以这种方式修改迁移文件（在本例中为**m160106_163154_test_table.php ）。**

```
<?php
   use yii\db\Schema;
   use yii\db\Migration;
   class m160106_163154_test_table extends Migration {
      public function safeUp() {
         $this->createTable("user", [
            "id" => Schema::TYPE_PK,
            "name" => Schema::TYPE_STRING,
            "email" => Schema::TYPE_STRING,
         ]);
         $this->batchInsert("user", ["name", "email"], [
            ["User1", "user1@gmail.com"],
            ["User2", "user2@gmail.com"],
            ["User3", "user3@gmail.com"],
            ["User4", "user4@gmail.com"],
            ["User5", "user5@gmail.com"],
            ["User6", "user6@gmail.com"],
            ["User7", "user7@gmail.com"],
            ["User8", "user8@gmail.com"],
            ["User9", "user9@gmail.com"],
            ["User10", "user10@gmail.com"],
            ["User11", "user11@gmail.com"],
         ]);
      }
      public function safeDown() {
         $this->dropTable('user');
      }
   }
?>

```

上述迁移创建了一个包含以下字段的**用户**表：id、name 和 email。它还添加了一些演示用户。

**步骤 5** - 在项目根目录内**运行 ./yii migrate**将迁移应用到数据库。

**步骤 6** - 现在，我们需要为**用户**表创建一个模型。为了简单起见，我们将使用**Gii**代码生成工具。打开这个**网址： http://localhost:8080/index.php?r=gii**。然后，单击“模型生成器”标题下的“开始”按钮。填写表名称（“user”）和模型类（“MyUser”），单击“预览”按钮，最后单击“生成”按钮。

![准备数据库](img/291da3aa695c1df63d47c5a46527f634.png)

MyUser 模型应出现在 models 目录中。

## 实际排序

**步骤 1** - 将**actionSorting**方法添加到**SiteController**。

```
public function actionSorting() {
   //declaring the sort object
   $sort = new Sort([
      'attributes' => ['id', 'name', 'email'], 
   ]);
   //retrieving all users
   $models = MyUser::find()
      ->orderBy($sort->orders)
      ->all();
   return $this->render('sorting', [
      'models' => $models,
      'sort' => $sort,
   ]);
}

```

**步骤 2** -在views/site文件夹**中创建一个名为sorting的****视图**文件。

 **```
<?php
   // display links leading to sort actions
   echo $sort->link('id') . ' | ' . $sort->link('name') . ' | ' . $sort->link('email');
?><br/>
<?php foreach ($models as $model): ?>
   <?= $model->id; ?>
   <?= $model->name; ?>
   <?= $model->email; ?>
   <br/>
<?php endforeach; ?>

```

**步骤 3** - 现在，如果您在 Web 浏览器中输入**http://localhost:8080/index.php?r=site/sorting** ，您可以看到 id、name 和 email 字段是可排序的，如下图所示。

![排序动作](img/62e397af87e827e35bebe09d8938feec.png)***