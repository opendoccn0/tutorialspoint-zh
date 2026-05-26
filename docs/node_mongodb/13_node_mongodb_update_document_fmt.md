# Node 和 MongoDB - 更新文档

要更新集合的文档，您可以使用`collection.updateOne()`或`collection.updateMany()`方法来更新一个或多个文档。

```javascript
database.collection("sampleCollection").updateOne(query,updates, function(error, result) {
   if (error) throw error;
   console.log('Document Updated');
});
database.collection("sampleCollection").updateMany(query,updates, function(error, result) {
   if (error) throw error;
   console.log(result.result.nModified + " document(s) updated");
});
```

## 例子

尝试以下示例来更新 mongodb 集合中的文档 -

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
   database.collection("sampleCollection").updateOne({First_Name:'Mahesh'},
      { $set: { e_mail: 'maheshparashar@gmail.com' } }, function(error, result) {
      if (error) throw error;
      console.log('Document Updated.');
   });
   // close the connection
   client.close();
});
```

## 输出

使用 Node 执行`mongodb_example.js`脚本并验证输出。

```bash
node mongodb_example.js
Connected!
Document Updated.
```