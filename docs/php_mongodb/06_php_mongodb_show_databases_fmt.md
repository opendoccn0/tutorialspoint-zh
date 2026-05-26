# PHP 和 MongoDB - 显示数据库

执行任何操作的第一步是创建一个 `Manager` 实例。

```php
// Connect to MongoDB using Manager Instance
$manager = new MongoDB\Driver\Manager("mongodb://localhost:27017");
```

第二步是在数据库上准备并执行命令以显示可用数据库的列表。

```php
// Create a Command Instance
$databaseList = new MongoDB\Driver\Command(["listDatabases" => 1]);

// Execute the command on the database
$cursor = $manager->executeCommand("admin", $databaseList);
```

## 例子

尝试以下示例列出 MongoDB 服务器中默认可用的数据库 -

将以下示例复制并粘贴为 `mongodb_example.php` -

```php
<?php
   try {
      // connect to mongodb
      $manager = new MongoDB\Driver\Manager("mongodb://localhost:27017");

      // Create a Command Instance
      $databaseList = new MongoDB\Driver\Command(["listDatabases" => 1]);

      // Execute the command on the database
      $cursor = $manager->executeCommand("admin", $databaseList);

      $databases = current($cursor->toArray());

      foreach ($databases->databases as $database) {    
         echo $database->name . "<br/>";
      }
   } catch (MongoDB\Driver\Exception\Exception $e) {	   
      echo "Exception:", $e->getMessage(), "\n";
   }
?>
```

## 输出

访问部署在 apache Web 服务器上的 `mongodb_example.php` 并验证输出。

```
admin
config
local
```