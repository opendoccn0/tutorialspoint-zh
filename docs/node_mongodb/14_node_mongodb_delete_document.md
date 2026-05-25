# Node 和 MongoDB - 删除文档

* * *

要删除集合中的文档，可以使用**collection.deleteOne()**或 **collection.deleteMany()**方法删除一个或多个文档。

```
database.collection("sampleCollection").deleteOne(query, function(error, result) {
   if (error) throw error;
   console.log('Document deleted.');
});
database.collection("sampleCollection").deleteMany(query, function(error, result) {
   if (error) throw error;
   console.log(result.result.n + " document(s) deleted.");
});

```

### 例子

尝试以下示例来删除 mongodb 集合中的文档 -

将以下示例复制并粘贴为 mongodb_example.js -

```
const MongoClient = require('mongodb').MongoClient;
// Prepare URL
const url = "mongodb://localhost:27017/";
// make a connection to the database
MongoClient.connect(url, function(error, client) {
   if (error) throw error;
   console.log("Connected!");
   // Connect to the database
   const database = client.db('myDb');   database.collection("sampleCollection").deleteOne({First_Name:'Mahesh'}, function(error, result) {
      if (error) throw error;
      console.log('Document Deleted.');
   });   
   // close the connection
   client.close();
});

```

## 输出

使用 Node 执行 mysql_example.js 脚本并验证输出。

```
node mongodb_example.js
Connected!
Document Deleted.

```