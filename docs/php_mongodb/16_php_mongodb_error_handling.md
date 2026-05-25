# PHP 和 MongoDB - 错误处理

* * *

MongoDB 驱动程序操作在任何数据库操作的情况下都会引发异常，并且可以使用以下语法轻松捕获异常：

```
try {

} catch (MongoDB\Driver\Exception\Exception $e) {	   
   echo "Exception:", $e->getMessage(), "<br/>";
   echo "File:", $e->getFile(), "<br/>";
   echo "Line:", $e->getLine(), "<br/>";    
}

```

### 例子

尝试以下示例来检查 MongoDB 服务器中的数据库操作错误 -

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
      echo "Exception:", $e->getMessage(), "<br/>";
      echo "File:", $e->getFile(), "<br/>";
      echo "Line:", $e->getLine(), "<br/>";
   }
?>

```

## 输出

访问部署在 apache Web 服务器上的 mongodb_example.php 并验证输出。

```
Exception:Collection already exists. NS: myDb.sampleCollection
File: \htdocs\php_mongodb\mongodb_example.php
Line:10

```