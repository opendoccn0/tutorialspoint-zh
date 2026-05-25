# PHP 和 MongoDB - 删除文档

* * *

执行任何操作的第一步是创建一个 Manager 实例。

```
// Connect to MongoDB using Manager Instance
$manager = new MongoDB\Driver\Manager("mongodb://localhost:27017");

```

第二步是准备并执行一个bulkWrite 对象来删除集合中的记录。

```
// Create a BulkWrite Object
$bulk = new MongoDB\Driver\BulkWrite(['ordered' => true]);

$bulk->delete(['First_Name' => "Mahesh"]);

// Execute the commands.
$result = $manager->executeBulkWrite('myDb.sampleCollection', $bulk);

```

### 例子

尝试以下示例来删除 MongoDB 服务器中集合的文档 -

将以下示例复制并粘贴为 mongodb_example.php -

```
<?php
   try {
      $bulk = new MongoDB\Driver\BulkWrite(['ordered' => true]);

      $bulk->delete(['First_Name' => "Mahesh"]);

      // connect to mongodb
      $manager = new MongoDB\Driver\Manager("mongodb://localhost:27017");

      $result = $manager->executeBulkWrite('myDb.sampleCollection', $bulk);

      echo "Document deleted."
   } catch (MongoDB\Driver\Exception\Exception $e) {	   
      echo "Exception:", $e->getMessage(), "\n";
   }
?>

```

## 输出

访问部署在 apache Web 服务器上的 mongodb_example.php 并验证输出。

```
Document deleted.

```