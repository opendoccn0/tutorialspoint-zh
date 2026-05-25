# PouchDB - 复制

* * *

PouchDB 最重要的功能之一是复制，即您可以复制数据库。您可以复制本地存储的 PouchDB 实例或远程存储的 CouchDB 实例。

### 句法

以下是在 PouchDB 中复制数据库的语法。**此处，源数据库**的副本是目标。对于此方法，您可以直接以字符串格式传递源数据库和目标数据库的位置，也可以传递表示它们的对象。

```
PouchDB.replicate(source, target, [options])

```

源和目标都可以是 PouchDB 实例或 CouchDB 实例。

## 将 LocalDB 复制到 CouchDB

假设PouchDB中有一个名为**sample_database的**数据库，它包含3个文档doc1、doc2和doc3，其内容如下所示。

```
doc1 = {_id: '001', name: 'Ram', age: 23, Designation: 'Programmer'} 
doc2 = {_id: '002', name: 'Robert', age: 24, Designation: 'Programmer'} 
doc3 = {_id: '003', name: 'Rahim', age: 25, Designation: 'Programmer'}

```

**以下示例创建了本地存储在 CouchDB 中的名为sample_database**的数据库的副本。

```
//Requiring the package 
var PouchDB = require('PouchDB');

var localdb = 'sample_database';

//Creating remote database object 
var remotedb = 'http://localhost:5984/sample_database';

//Replicating a local database to Remote 
PouchDB.replicate(localDB, remoteDB); 
console.log ("Database replicated successfully");

```

**将以上代码保存在名为Replication_example.js**的文件中。打开命令提示符并使用**节点**执行 JavaScript 文件，如下所示。

```
C:\PouchDB_Examples >node Replication_example.js

```

这会在 CouchDB 实例中创建名为 example_database 的数据库的副本，并在控制台上显示一条消息，如下所示。

```
Database replicated successfully

```

**您可以通过单击以下链接http://127.0.0.1:5984/_utils/index.html**来验证数据库是否已复制到您的 CouchDB 实例中。

单击后，您可以看到 CouchDB 中的数据库列表。您还可以观察到此处创建了数据库**sample_database**的副本。

![示例数据库](img/c74813040357d412bc6bfcaffcc0e37a.png)

如果选择复制的数据库，您可以查看其内容，如下所示。

![复制数据库](img/260f5c9819f41de6ec46dbcf165b3391.png)

## 将 CouchDB 复制到 PouchDB

假设CouchDB中有一个名为**Remote_Database的**数据库，它包含3个文档，doc1、doc2和doc3，其内容如下所示。

```
doc1 = {_id: '001', name: 'Geeta', age: 25, Designation: 'Programmer'}
doc2 = {_id: '002', name: 'Zara Ali', age: 24, Designation: 'Manager'}
doc3 = {_id: '003', name: 'Mary', age: 23, Designation: 'Admin'}

```

**以下示例创建了名为Remote_Database**的数据库的副本，该副本存储在本地存储中的 CouchDB 中。

```
//Requiring the package
var PouchDB = require('PouchDB');

var localdb = 'sample_database';

var remotedb = 'http://localhost:5984/sample_database1';

//Replicating a local database to Remote
PouchDB.replicate(remotedb, localdb);
console.log("Database replicated successfully");

```

将以上代码保存在名为**Replication_example2.js**的文件中。打开命令提示符并使用**节点**执行 JavaScript 文件，如下所示。

```
C:\PouchDB_Examples >node Replication_example2.js

```

**这会在 PouchDB 实例中创建名为remote_database**的数据库的副本，并在控制台上显示一条消息，如下所示。

```
Database replicated successfully

```

您可以通过执行以下代码来验证数据库是否已复制到您的 Pouch 实例中。

```
//Requiring the package
var PouchDB = require('PouchDB');

//Creating the database object
var db = new PouchDB('remote_database');

//Retrieving all the documents in PouchDB
db.allDocs({include_docs: true, attachments: true}, function(err, docs) {
   if (err) {
      return console.log(err);
   } else {
      console.log(docs.rows);
   }
});

```

如果在执行上述代码时复制数据库，您将获得复制数据库的内容，如下所示。

```
[ 
   { 
      id: '001', 
      key: '001', 
      value: { rev: '1-23cf3767e32a682c247053b16caecedb' }, 
      doc: { 
         name: 'Geeta', 
         age: 25, 
         Designation: 'Programmer', 
         _id: '001',
         _rev: '1-23cf3767e32a682c247053b16caecedb' 
      } 
   }, 
   { 
      id: '002', 
      key: '002', 
      value: { rev: '1-d5bcfafbd4d4fae92fd7fc4fdcaa3a79' }, 
      doc: { 
         name: 'Zara Ali', 
         age: 24, 
         Designation: 'Manager', 
         _id: '002',
         _rev: '1-d5bcfafbd4d4fae92fd7fc4fdcaa3a79' 
      } 
   }, 
   { 
      id: '003', 
      key: '003', 
      value: { rev: '1-c4cce025dbd30d21e40882d41842d5a4' }, 
      doc: { 
         name: 'Mary', 
         age: 23, 
         Designation: 'Admin', 
         _id: '003', 
         _rev: '1-c4cce025dbd30d21e40882d41842d5a4' 
      } 
   } 
]

```