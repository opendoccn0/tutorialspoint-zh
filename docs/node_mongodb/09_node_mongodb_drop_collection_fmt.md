# Node 和 MongoDB - 删除集合

要删除集合，可以使用`collection.drop()`方法删除集合。

```javascript
MongoClient.connect(url, function(error, client) {
   // Connect to the database
   const database = client.db('myDb');
   // drop the collection
   database.collection('sampleCollection').drop(function(error, status) {
      if (error) throw error;
      if (status) {
         console.log("Collection deleted");		  
      }      
   });
});
```

### 例子

尝试以下示例来删除 mongodb 集合 -

将以下示例复制并粘贴为`mongodb_example.js` -

```javascript
const MongoClient = require('mongodb').MongoClient;
// Prepare URL
const url = "mongodb://localhost:27017/";
// make a connection to the database
MongoClient.connect(url, function(error, client) {
   if (error) throw error;
   console.log("Connected!");
   // Connect to the database
   const database = client.db('myDb');
   // Create the collection
   database.collection('sampleCollection').drop(function(error, status) {
      if (error) throw error;
      if (status) {
         console.log("Collection deleted.");		  
      }      
   });
   // close the connection
   client.close();
});
```

## 输出

使用`Node`执行`mongodb_example.js`脚本并验证输出。

```bash
node mongodb_example.js
Connected!
Collection deleted.
```