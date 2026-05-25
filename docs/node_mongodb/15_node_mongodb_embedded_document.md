# Node 和 MongoDB - 嵌入式文档

* * *

要在数据库集合中插入嵌入文档，您可以使用**collection.insertOne()**或 **collection.insertMany()**方法插入一个或多个文档。

```
database.collection("sampleCollection").insertOne(firstDocument, function(error, res) {
   if (error) throw error;
   console.log("1 document inserted");
});
database.collection("sampleCollection").insertMany(documents, function(error, res) {
   if (error) throw error;
   console.log("Documents inserted: " + res.insertedCount);
});

```

### 例子

尝试以下示例在 mongodb 集合中插入文档 -

将以下示例复制并粘贴为 mongodb_example.js -

```
const MongoClient = require('mongodb').MongoClient;

// Prepare URL
const url = "mongodb://localhost:27017/";

const firstPost = {
   title : 'MongoDB Overview',
   description : 'MongoDB is no SQL database',
   by: 'tutorials point',
   url: 'http://www.tutorialspoint.com',
   comments: [{
      user: 'user1',
      message: 'My First Comment',
      dateCreated: '20/2/2020',
      like: 0
   },
   {
      user: 'user2',
      message: 'My Second Comment',
      dateCreated: '20/2/2020',
      like: 0
   }]
};
// make a connection to the database
MongoClient.connect(url, function(error, client) {
   if (error) throw error;
   console.log("Connected!");
   // Connect to the database
   const database = client.db('posts');     
   database.collection("samplePost").insertOne(firstPost, function(error, res) {
   if (error) throw error;
      console.log("1 document inserted");
   });  
   // close the connection
   client.close();
});

```

## 输出

使用 Node 执行 mysql_example.js 脚本并验证输出。

```
node mongodb_example.js
Connected.
1 document inserted

```