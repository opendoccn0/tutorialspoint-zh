# PouchDB - 删除批次

* * *

**您可以使用bulkDocs()**方法一次删除PouchDB中的文档数组。为此，您需要创建一个要删除的文档数组，其中每个文档应包含**_id**和**_rev**。除了这些之外，您还必须添加另一个键值对**_deleted: true**。

**假设 PouchDB 本地存储的名为my_database**的数据库包含 3 个文档，即 doc1、doc2、doc3，其内容如下。

```
doc1 = {_id: '001', name: 'Ram', age: 23, Designation: 'Programmer'}
doc2 = {_id: '002', name: 'Robert', age: 24, Designation: 'Programmer'}
doc3 = {_id: '003', name: 'Rahim', age: 25, Designation: 'Programmer'}

```

并说，我们必须删除所有三个文档。然后，首先您需要获取它们的**_rev**值。因此，请使用以下代码获取这些文档的内容。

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

将上面的代码保存为**bulk_fetch.js**。执行上述程序将为您提供数据库中文档的 _id 和 _rev 值，如下所示。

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

**现在，您可以使用各自的_id**和**_rev**值删除文档，如下所示。

```
//Requiring the package
var PouchDB = require('PouchDB');

//Creating the database object
var db = new PouchDB('my_database');

//Preparing the document
docs = [{_id : '001', _rev: '2-77f3a9974dd578d12f3f2a33aae64c8d', _deleted : true },
      {_id : '002', _rev: '2-43966007568ce9567c96422195fcfa0d', _deleted : true }, 
      {_id : '003', _rev: '2-6c5349652527f4f39583ff14f23cd677',_deleted : true }]

//Deleting Documents
db.bulkDocs(docs, function(err, response) {
   if (err) {
      return console.log(err);
   } else {
      console.log(response+"Documents deleted Successfully");
   }
});

```

将以上代码保存在名为**Delete_All_Document.js**的文件中。打开命令提示符并使用节点执行 JavaScript 文件，如下所示。

```
C:\PouchDB_Examples >node Delete_All_Document.js

```

**这将删除本地存储的名为my_database 的**数据库中存在的所有文档，并显示以下消息。

```
Documents Deleted Successfully

```

现在，如果执行**bulk_fetch.js**程序，您可以在控制台上观察到一个空大括号，表明数据库为空，如下所示。

```
[]

```

## 从远程数据库批量删除

您可以更新远程存储在服务器上的数据库 (CouchDB) 中的所有文档。

为此，您需要传递 CouchDB 中数据库的路径（而不是数据库名称），其中包含要读取的文档。

### 例子

假设CouchDB服务器中有一个名为**my_database的数据库。****然后，如果您使用 URL http://127.0.0.1:5984/_utils/index.html**验证 CouchDB 中的数据库列表，您将获得以下屏幕截图。

![从远程数据库批量删除](img/65b8e2cd734f029cbdfaf3cf5f69f95e.png)

**如果我们选择名为my_database**的数据库，您可以观察到它包含 3 个文档，如下面的屏幕截图所示。

![删除批次](img/a5876702701159e6f5463e2f83a9a702.png)

以下是删除存储在 CouchDB 服务器中名为**my_database 的**数据库中存在的所有文档的示例。

```
//Requiring the package
var PouchDB = require('PouchDB');

//Creating the database object
var db = new PouchDB('http://localhost:5984/my_database');

//Preparing the document
docs = [{_id : '001', _rev: '4-6bc8d9c7a60fed2ed1667ec0740c1f39', _deleted : true },
      {_id : '002', _rev: '2-1aa24ce77d96bb9d2a0675cdf1e113e0', _deleted : true },
      {_id : '003', _rev: '2-fa113149ba618eda77f73072974a2bc1',_deleted : true }]

//Deleting Documents
db.bulkDocs(docs, function(err, response) {
   if (err) {
      return console.log(err);
   } else {
      console.log("Documents deleted Successfully");
   }
});

```

**将以上代码保存在名为Remote_delete_AllDocuments.js**的文件中。打开命令提示符并使用节点执行 JavaScript 文件，如下所示。

```
C:\PouchDB_Examples >node Remote_Delete_AllDocuments.js

```

**这将删除存储在 CouchDB 中名为my_database 的**数据库中存在的所有给定文档的内容，并显示以下消息。

```
Documents Deleted Successfully

```