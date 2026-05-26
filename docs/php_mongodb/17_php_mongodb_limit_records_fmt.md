# PHP 和 MongoDB - 限制记录

***

执行任何操作的第一步是创建一个 `Manager` 实例。

```
// Connect to MongoDB using Manager Instance
$manager = new MongoDB\Driver\Manager("mongodb://localhost:27017");
```

第二步是准备并执行一个查询对象来记录集合中的内容，并向其传递过滤器和选项以限制搜索结果。

```
$filter = [];
$options = ['limit' => 1];
// Create a Query Object
$query = new MongoDB\Driver\Query($filter, $options);

// Execute the query
$rows = $manager->executeQuery("testdb.sampleCollection", $query);
```

## 例子

尝试以下示例来限制 MongoDB 服务器中的搜索结果 -

将以下示例复制并粘贴为 `mongodb_example.php` -

```
<?php
   try {
      // connect to mongodb
      $manager = new MongoDB\Driver\Manager("mongodb://localhost:27017");

      $filter = [];
      $options = ['limit' => 1];

      // Create a Query Object
      $query = new MongoDB\Driver\Query($filter, $options);

      // Execute the query
      $rows = $manager->executeQuery("myDb.sampleCollection", $query);

      foreach ($rows as $row) {  
         printf("First Name: %s, Last Name: %s.<br/>", $row->First_Name, $row->Last_Name);   
      }
   } catch (MongoDB\Driver\Exception\Exception $e) {	   
      echo "Exception:", $e->getMessage(), "\n";
   }
?>
```

## 输出

访问部署在 apache Web 服务器上的 `mongodb_example.php` 并验证输出。

```
First Name: Radhika, Last Name: Sharma.
```