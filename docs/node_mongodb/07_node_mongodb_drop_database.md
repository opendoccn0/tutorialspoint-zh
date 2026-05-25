# Node 和 MongoDB - 删除数据库

* * *

要删除数据库，可以使用**database.drop()**方法删除选定的数据库。

```
MongoClient.connect(url, function(error, client) {
   // Connect to the database
   const database = client.db('myDb');  
   // Drop the database
   database.dropDatabase();
});

```

### 例子

尝试以下示例来删除 mongodb 数据库 -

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
   const database = client.db('myDb');   
   // Drop the database
   database.dropDatabase();   
   console.log("Database dropped!");
   // close the connection
   client.close();
});

```

## 输出

使用 Node 执行 mysql_example.js 脚本并验证输出。

```
node mongodb_example.js
Connected!
Database dropped!

```