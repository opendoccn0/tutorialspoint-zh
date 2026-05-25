# PHP 和 MongoDB - 显示集合

* * *

执行任何操作的第一步是创建一个 Manager 实例。

```
// Connect to MongoDB using Manager Instance
$manager = new MongoDB\Driver\Manager("mongodb://localhost:27017");

```

第二步是在数据库上准备并执行命令以显示可用集合的列表。

```
// Create a Command Instance
$collectionList = new MongoDB\Driver\Command(["listCollections" => 1]);

// Execute the command on the database
$cursor = $manager->executeCommand("myDb", $collectionList);

```

### 例子

尝试以下示例列出 MongoDB 服务器中数据库的集合 -

将以下示例复制并粘贴为 mongodb_example.php -

```
<?php
   try {
      // connect to mongodb
      $manager = new MongoDB\Driver\Manager("mongodb://localhost:27017");

      // Create a Command Instance
      $collectionList = new MongoDB\Driver\Command(["listCollections" => 1]);

      // Execute the command on the database
      $cursor = $manager->executeCommand("myDb", $collectionList);

      $collections = $cursor->toArray();

      foreach ($collections as $collection) {    
         echo $collection->name . "<br/>";
      }
   } catch (MongoDB\Driver\Exception\Exception $e) {	   
      echo "Exception:", $e->getMessage(), "\n";
   }
?>

```

## 输出

访问部署在 apache Web 服务器上的 mongodb_example.php 并验证输出。

```
sampleCollection

```