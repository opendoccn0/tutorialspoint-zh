# Yii - 数据提供者

* * *

Yii 提供了一组封装分页和排序的数据提供者类。数据提供者实现 yii\data\DataProviderInterface。它支持检索排序和分页数据。数据提供者通常使用数据小部件。

Yii 包括 -

*   **ActiveDataProvider** - 使用**yii\db\ActiveQuery**或**yii\db\Query**从数据库查询数据。

*   **SqlDataProvider** - 执行 SQL 并以数组形式返回数据。

*   **ArrayDataProvider** - 获取一个大数组并返回其中的一个切片。

您可以通过配置数据提供者的分页和排序属性来定义数据提供者的排序和**分页****Behave**。数据小部件，例如**yii\grid\GridView ，有一个名为****dataProvider**的属性，它采用数据提供程序实例并在屏幕上显示数据。

 ******## 准备数据库

**步骤 1** - 创建一个新数据库。数据库可以通过以下两种方式准备。

*   在终端中运行*mysql -u root –p*。

*   **通过CREATE DATABASE** helloworld CHARACTER SET utf8 COLLATE utf8_general_ci;创建一个新数据库；

**步骤 2 - 在****config/db.php**文件中配置数据库连接。以下配置适用于当前使用的系统。

```
<?php
   return [
      'class' => 'yii\db\Connection',
      'dsn' => 'mysql:host = localhost;dbname = helloworld',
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

![生成按钮](img/291da3aa695c1df63d47c5a46527f634.png)

MyUser 模型应出现在 models 目录中。

## 主动数据提供者

**步骤 1** -在**SiteController内创建一个名为****actionDataProvider**的函数。

 **```
public function actionDataProvider(){
   $query = MyUser::find();
   $provider = new ActiveDataProvider([
      'query' => $query,
      'pagination' => [
         'pageSize' => 2,
      ],
   ]);
   // returns an array of users objects
   $users = $provider->getModels();
   var_dump($users);
}

```

**在上面的代码中，我们定义了ActiveDataProvider**类的实例并从第一页显示用户。yii **\data\ActiveDataProvider**类使用数据库应用程序组件作为数据库连接。

**步骤 2** - 如果输入本地主机地址**http://localhost:8080/index.php?r=site/dataprovider**，您将看到以下输出。

![主动数据提供者](img/d8f0c04b1ebdddd98cc839458aa60e3a.png)

## SQL数据提供者

yii **\data\SqlDataProvider**类使用原始 SQL 语句。

**步骤 1** - 以这种方式修改**actionDataProvider方法。**

```
public function actionDataProvider() {
   $count = Yii::$app->db->createCommand('SELECT COUNT(*) FROM user')->queryScalar();
   $provider = new SqlDataProvider([
      'sql' => 'SELECT * FROM user',
      'totalCount' => $count,
      'pagination' => [
         'pageSize' => 5,
      ],
      'sort' => [
         'attributes' => [
            'id',
            'name',
            'email',
         ],
      ],
   ]);
   // returns an array of data rows
   $users = $provider->getModels();
   var_dump($users);
}

```

**步骤 2** - 在 Web 浏览器的地址栏中输入**http://localhost:8080/index.php?r=site/data-provider**，您将看到以下输出。

![SQL 数据提供程序输出](img/14c9cbade15ae0280d9f0cfa69ec032e.png)

## 数组数据提供者

yii **\data\ArrayDataProvider**类最适合处理大数组。该数组中的元素可以是 DAO 的查询结果或 Active Record 实例。

**步骤 1** - 以这种方式修改**actionDataProvider方法。**

```
public function actionDataProvider() {
   $data = MyUser::find()->asArray()->all();
   $provider = new ArrayDataProvider([
      'allModels' => $data,
      'pagination' => [
         'pageSize' => 3,
      ],
      'sort' => [
         'attributes' => ['id', 'name'],
      ],
   ]);
   // get the rows in the currently requested page
   $users = $provider->getModels();
   var_dump($users);
}

```

**步骤 2** - 如果您通过 Web 浏览器访问地址**http://localhost:8080/index.php?r=site/data-provider**，您将看到以下输出。

![数组数据提供程序输出](img/461f5a68e86e7e26d09ab372c4a57cc7.png)

请注意，与 SQL Data Provider 和 Active Data Provider 不同，Array Data Provider 将所有数据加载到内存中，因此效率较低。********