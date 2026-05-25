# PHP 和 MongoDB - 创建集合

* * *

执行任何操作的第一步是创建一个 Manager 实例。

```
// Connect to MongoDB using Manager Instance
$manager = new MongoDB\Driver\Manager("mongodb://localhost:27017");

```

第二步是准备并执行命令来创建集合。

```
// Create a Command Instance
$createCollection = new MongoDB\Driver\Command(["create" => "sampleCollection"]);

// Execute the command on the database
$cursor = $manager->executeCommand("myDb", $createCollection);

```

### 例子

尝试以下示例在 MongoDB 服务器中创建集合 -

将以下示例复制并粘贴为 mongodb_example.php -

```
<?php
   try {
      // connect to mongodb
      $manager = new MongoDB\Driver\Manager("mongodb://localhost:27017");

      // Create a Command Instance
      $createCollection = new MongoDB\Driver\Command(["create" => "sampleCollection"]);

      // Execute the command on the database
      $cursor = $manager->executeCommand("myDb", $createCollection);

      echo "Collection created.";
   } catch (MongoDB\Driver\Exception\Exception $e) {	   
      echo "Exception:", $e->getMessage(), "\n";
   }
?>

```

## 输出

访问部署在 apache Web 服务器上的 mongodb_example.php 并验证输出。

```
Collection created.

```