# PouchDB - 批量更新

* * *

**您可以使用bulkDocs()**方法一次更新PouchDB中的文档数组。为此，您需要创建一个文档数组，其中每个文档包含**_id、_rev**和要更新的值。

**假设 PouchDB 本地存储的名为my_database**的数据库包含 3 个文档，即 doc1、doc2、doc3，其内容如下。

```
doc1 = {_id: '001', name: 'Ram', age: 23, Designation: 'Programmer'}
doc2 = {_id: '002', name: 'Robert', age: 24, Designation: 'Programmer'}
doc3 = {_id: '003', name: 'Rahim', age: 25, Designation: 'Programmer'}

```

假设我们必须将所有 3 个文档中的年龄值增加 2 年。为此，首先您需要获取**_rev**值。因此，请使用以下代码获取这些文档的内容。

```
//Requiring the package
var PouchDB = require('PouchDB');

//Creating the database object
var db = new PouchDB('my_database');

//Retrieving all the documents in PouchDB
db.allDocs({include_docs: true},function(err, docs) {
   if (err) {
      return console.log(err);
   } else {
      console.log(docs.rows);
   }
});

```

将上面的代码保存为**bulk_fetch.js**。执行时，上述程序会为您提供数据库中文档的 _id 和 _rev 值，如下所示。

```
[ 
   { 
      id: '001',
      key: '001',
      value: { rev: '1-1604b0c3ff69dc1e261265fd60808404' } 
   },
   { 
      id: '002',
      key: '002',
      value: { rev: '1-b5e49db7e984841bf12a13e3ee548125' } 
   },
   { 
      id: '003',
      key: '003',
      value: { rev: '1-a7b342786ecc707aa91f3b321a177b51' } 
   } 
]

```

**现在，您可以使用各自的_id**和**_rev**值更新文档，如下所示。

```
//Requiring the package
var PouchDB = require('PouchDB');

//Creating the database object
var db = new PouchDB('my_databas');

//Preparing the document
docs = [{_id : '001', _rev: '1-1604b0c3ff69dc1e261265fd60808404', age : 25, },
      {_id : '002', _rev: '1-b5e49db7e984841bf12a13e3ee548125', age : 26, },
      {_id : '003', _rev: '1-a7b342786ecc707aa91f3b321a177b51', age : 27 }]

//Updating the documents in bulk
db.bulkDocs(docs, function(err, response) {
   if (err) {
      return console.log(err);
   } else {
      console.log("Documents Updated Successfully");
   }
});

```

将以上代码保存在名为**Update_All_Document.js**的文件中。打开命令提示符并使用节点执行 JavaScript 文件，如下所示。

```
C:\PouchDB_Examples >node Update_All_Document.js

```

**这将更新本地存储的名为my_database 的**数据库中存在的所有文档，并显示以下消息。

```
Documents Updated Successfully

```

现在，如果您通过在回调之前将**{include_docs: true}**作为参数添加到**allDocs()函数来执行****bulk_fetch.js程序，那么您将可以看到文档的值已更新，如下所示。**

 ****```
[ 
   { 
      id: '001',
      key: '001',
      value: { rev: '2-77f3a9974dd578d12f3f2a33aae64c8d' },
      doc: { 
         age: 25,
         _id: '001',
         _rev: '2-77f3a9974dd578d12f3f2a33aae64c8d' 
      } 
   },
   { 
      id: '002',
      key: '002',
      value: { rev: '2-43966007568ce9567c96422195fcfa0d' },
      doc: { 
         age: 26,
         _id: '002',
         _rev: '2-43966007568ce9567c96422195fcfa0d' 
      } 
   },
   { 
      id: '003',
      key: '003',
      value: { rev: '2-6c5349652527f4f39583ff14f23cd677' },
      doc: { 
         age: 27,
         _id: '003',
         _rev: '2-6c5349652527f4f39583ff14f23cd677' 
      } 
   } 
]

```

## 从远程数据库批量更新

您可以更新远程存储在服务器上的数据库 (CouchDB) 中的所有文档。

为此，您需要传递 CouchDB 中数据库的路径（而不是数据库名称），其中包含要读取的文档。

### 例子

假设CouchDB服务器中有一个名为**my_database的数据库。****然后，如果您使用 URL http://127.0.0.1:5984/_utils/index.html**验证 CouchDB 中的数据库列表，您将获得以下屏幕截图。

![从远程数据库批量更新](img/0aa73a3bc87a7d872227df9fec170f04.png)

假设我们选择名为**my_database**的数据库，您可以观察到它包含 3 个文档，如下面的屏幕截图所示。

![更新批次](img/e079c5bd106dd13b63a329b068e4f5fc.png)

现在，使用以下代码获取这些文档的内容。

```
//Requiring the package
var PouchDB = require('PouchDB');

//Creating the database object
var db = new PouchDB('http://localhost:5984/my_database');

//Retrieving all the documents in PouchDB
db.allDocs({include_docs: true}, function(err, docs) {
   if (err) {
      return console.log(err);
   } else {
      console.log(docs.rows);
   }
});

```

将上面的代码保存为**remote_bulk_fetch.js**。执行时，上面的程序会为您提供数据库中所有文档的内容，如下所示。

```
[ 
   { 
      id: '001', 
      key: '001', 
      value: { rev: '3-552920d1ca372986fad7b996ce365f5d' }, 
      doc: { 
         _id: '001', 
         _rev: '3-552920d1ca372986fad7b996ce365f5d', 
         name: 'Raju', 
         age: 23, 
         designation: 'Designer' 
      } 
   },
   { 
      id: '002', 
      key: '002', 
      value: { rev: '1-9af15cb11054ebe03a7816bf6c5e4128' }, 
      doc: { 
         _id: '002', 
         _rev: '1-9af15cb11054ebe03a7816bf6c5e4128', 
         name: 'Robert', 
         age: 24, 
         Designation: 'Programmer' 
      } 
   }, 
   { 
      id: '003', 
      key: '003', 
      value: { rev: '1-3033b5a78e915c52fd37325d42eb3935' }, 
      doc: { 
         _id: '003',
         _rev: '1-3033b5a78e915c52fd37325d42eb3935',
         name: 'Rahim', 
         age: 25, 
         Designation: 'Programmer' 
      } 
   } 
]

```

以下是更新CouchDB 服务器中名为**my_database 的**数据库中存在的所有文档的示例。

```
//Requiring the package 
var PouchDB = require('PouchDB');

//Creating the database object 
var db = new PouchDB('http://localhost:5984/my_database'); 

//Preparing the document 
docs = [{_id : '001', _rev: '3-552920d1ca372986fad7b996ce365f5d', age : 24, }, 
      {_id : '002', _rev: '1-9af15cb11054ebe03a7816bf6c5e4128', age : 26, }, 
      {_id : '003', _rev: '1-3033b5a78e915c52fd37325d42eb3935', age : 27}]

//Inserting Document 
db.bulkDocs(docs, function(err, response) { 
   if (err) { 
      return console.log(err); 
   } else { 
      console.log(+"Documents Updated Successfully"); 
   } 
});

```

将以上代码保存在名为**Remote_Update_Document.js**的文件中。打开命令提示符并使用节点执行 JavaScript 文件，如下所示。

```
C:\PouchDB_Examples >node Remote_Update_Document.js

```

**这将更新存储在 CouchDB 中名为my_database**的数据库中存在的所有给定文档的内容，并显示以下消息。

```
Documents Updated Successfully

```

现在，如果您执行**remote_bulk_fetch.js**程序，您将可以看到文档的值已更新，如下所示。

```
[ 
   { 
      id: '001',
      key: '001',
      value: { rev: '4-6bc8d9c7a60fed2ed1667ec0740c1f39' },
      doc: { 
         _id: '001',
         _rev: '4-6bc8d9c7a60fed2ed1667ec0740c1f39',
         age: 25 
      } 
   },
   { 
      id: '002',
      key: '002',
      value: { rev: '2-1aa24ce77d96bb9d2a0675cdf1e113e0' },
      doc: { 
         _id: '002',
         _rev: '2-1aa24ce77d96bb9d2a0675cdf1e113e0',
         age: 26 
      } 
   },
   { 
      id: '003',
      key: '003',
      value: { rev: '2-fa113149ba618eda77f73072974a2bc1' },
      doc: { 
         _id: '003',
         _rev: '2-fa113149ba618eda77f73072974a2bc1',
         age: 27 
      } 
   } 
]

```****