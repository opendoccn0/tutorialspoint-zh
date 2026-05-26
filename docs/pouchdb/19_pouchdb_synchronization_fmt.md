# PouchDB - 同步

## 同步方法

您可以将 PouchDB 中本地存储的数据库与 CouchDB 中存储的数据库同步。在上一章中，我们了解了如何使用 PouchDB 复制数据库。在那里我们使用了`PouchDB.replicate(source,destination)`方法。

除此之外，我们还可以使用`replicate.to()`和`replicate.from()`方法将数据从本地数据库复制到远程数据库，以及从远程数据库复制到本地数据库，如下所示。

```javascript
//Replicating data from local database to remote database 
localDB.replicate.to(remoteDB);

//Replicating data from remote database to local database 
localDB.replicate.from(remoteDB);
```

其中，`localDB`是本地存储在PouchDB中的数据库对象，`remoteDB`是存储在CouchDB中的数据库对象。

### 例子

假设PouchDB中有一个名为`local_database`的数据库，它包含doc1、doc2和doc3 3个文档，其内容如下所示。

```javascript
doc1 = {_id: '003', name: 'Ram', age: 26, Designation: 'Programmer'} 
doc2 = {_id: '004', name: 'Robert', age: 27, Designation: 'Programmer'} 
doc3 = {_id: '005', name: 'Rahim', age: 28, Designation: 'Programmer'}
```

CouchDB中有一个名为`Remote_Database`的数据库，它包含2个文档doc1、doc2，其内容如下所示。

```javascript
doc1 = {_id: '001', name: 'Geeta', age: 25, Designation: 'Programmer'} 
doc2 = {_id: '002', name: 'Zara Ali', age: 24, Designation: 'Manager'}
```

以下是同步这两个数据库的示例，其中一个存储在 PouchDB 中，另一个存储在 CouchDB 中，使用`replicate.to()`和`replicate.from()`方法。

```javascript
//Requiring the package
var PouchDB = require('PouchDB');

//Creating local database object
var localDB = new PouchDB('local_database');

//Creating remote database object
var remoteDB = new PouchDB('http://localhost:5984/remote_database');

//Synchronising both databases
localDB.replicate.to(remoteDB);
remoteDB.replicate.from(localDB);
console.log("Databases synchronized successfully");
```

将以上代码保存在名为`Synchronising_databases.js`的文件中。打开命令提示符并使用`node`执行 JavaScript 文件，如下所示。

```bash
C:\PouchDB_Examples >node Synchronising_databases.js
```

这将同步两个数据库`remoteDB`和`localDB`，并在控制台上显示一条消息，如下所示。

```
Databases synchronized successfully.
```

同步两个数据库后，访问`http://127.0.0.1:5984/_utils/index.html`并选择`remote_database`。您可以观察到本地数据库的文档（003、004、005）已复制到该数据库中，如下所示。

![远程数据库](img/18a4ba228120dd83c41f1bc63fdf572a.png)

同样，如果您获取存储在 PouchDB 中的`local_database`的内容，您可以观察到存储在 CouchDB 中的数据库文档被复制到此处。

```json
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
      value: { rev: '1-bf4619471ac346fdde46cfa8fbf3587f' },
      doc: { 
         name: 'Ram',
         age: 26,
         Designation: 'Programmer',
         _id: '003',
         _rev: '1-bf4619471ac346fdde46cfa8fbf3587f' 
      } 
   },
   { 
      id: '004',
      key: '004',
      value: { rev: '1-29b8f803958c994e3eb37912a45d869c' },
      doc: { 
         name: 'Robert',
         age: 27,
         Designation: 'Programmer',
         _id: '004',
         _rev: '1-29b8f803958c994e3eb37912a45d869c' 
      } 
   },
   { 
      id: '005',
      key: '005',
      value: { rev: '1-0eb89f71998ffa8430a640fdb081abd2' },
      doc: { 
         name: 'Rahim',
         age: 28,
         Designation: 'Programmer',
         _id: '005',
         _rev: '1-0eb89f71998ffa8430a640fdb081abd2' 
      } 
   } 
]
```

您可以使用PouchDB提供的`sync()`方法来重写上面的程序，而不是使用`replicate.to()`和`replicate.from()`这两个方法，如下所示。

```javascript
//Requiring the package
var PouchDB = require('PouchDB');

//Creating local database object
var localDB = new PouchDB('local');

//Creating remote database object
var remoteDB = new PouchDB('http://localhost:5984/remote_database');

//Synchronising Remote and local databases
localDB.sync(remoteDB, function(err, response) {
   if (err) {
      return console.log(err);
   } else {
      console.log(response);
   }
});
```

执行上述程序时，它会同步两个数据库，并显示以下消息。

```json
{ 
   push: { 
      ok: true,
      start_time: Fri Mar 25 2016 15:54:37 GMT+0530 (India Standard Time),
      docs_read: 6,
      docs_written: 6,
      doc_write_failures: 0,
      errors: [],
      last_seq: 10,
      status: 'complete',
      end_time: Fri Mar 25 2016 15:54:37 GMT+0530 (India Standard Time) 
   },
   pull: { 
      ok: true,
      start_time: Fri Mar 25 2016 15:54:37 GMT+0530 (India Standard Time),
      docs_read: 0,
      docs_written: 0,
      doc_write_failures: 0,
      errors: [],
      last_seq: 2,
      status: 'complete',
      end_time: Fri Mar 25 2016 15:54:37 GMT+0530 (India Standard Time) 
   } 
}
```