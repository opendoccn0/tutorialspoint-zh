# Node 和 MongoDB - 显示数据库

要显示数据库，您可以使用`admin.listDatabases()`方法来获取所有数据库的名称，其中`admin`代表管理类。

```javascript
MongoClient.connect(url, function(error, client) {
   // Use the admin database for the operation
   const adminDb = client.db('myDb').admin();
   // List all the available databases
   adminDb.listDatabases(function(err, dbs) {
      console.log(dbs);
   });
});
```

## 例子

尝试以下示例连接到 MongoDB 服务器 -

将以下示例复制并粘贴为`mongodb_example.js` -

```javascript
const MongoClient = require('mongodb').MongoClient;
// Prepare URL
const url = "mongodb://localhost:27017/";
// make a connection to the database
MongoClient.connect(url, function(error, client) {
   if (error) throw error;
   console.log("Connected!");
   // Use the admin database for the operation
   const adminDb = client.db('myDb').admin();
   // List all the available databases
   adminDb.listDatabases(function(err, dbs) {
      console.log(dbs);
   });
   // close the connection
   client.close();
});
```

### 输出

使用`node`执行`mongodb_example.js`脚本并验证输出。

```bash
node mongodb_example.js
```

```
Connected!
{
  databases: [
    { name: 'admin', sizeOnDisk: 40960, empty: false },
    { name: 'config', sizeOnDisk: 36864, empty: false },
    { name: 'local', sizeOnDisk: 73728, empty: false }
  ],
  totalSize: 151552,
  ok: 1
}
```