# PHP 和 MongoDB - 删除数据库

***

执行任何操作的第一步是创建一个 `Manager` 实例。

```
// Connect to MongoDB using Manager Instance
$manager = new MongoDB\Driver\Manager("mongodb://localhost:27017");
```

第二步是准备并执行删除数据库的命令。

```
// Create a Command Instance
$dropDatabase = new MongoDB\Driver\Command(["dropDatabase" => 1]);

// Execute the command on the database
$cursor = $manager->executeCommand("myDb", $dropDatabase);
```

### 例子

尝试以下示例来删除 MongoDB 服务器中的数据库 -

将以下示例复制并粘贴为 `mongodb_example.php` -

```
<?php
   try {
      // connect to mongodb
      $manager = new MongoDB\Driver\Manager("mongodb://localhost:27017");

      // Create a Command Instance
      $dropDatabase = new MongoDB\Driver\Command(["dropDatabase" => 1]);

      // Execute the command on the database
      $cursor = $manager->executeCommand("myDb", $dropDatabase);

      echo "Database dropped.";
   } catch (MongoDB\Driver\Exception\Exception $e) {	   
      echo "Exception:", $e->getMessage(), "\n";
   }
?>
```

## 输出

访问部署在 `apache` Web 服务器上的 `mongodb_example.php` 并验证输出。

```
Database dropped.
```