# PouchDB - 创建批次

* * *

**您可以使用db.bulkDocs()**方法在 PouchDB 中创建文档数组（批量）。在创建文档时，如果我们不提供 _id 值，则使用此方法，PouchDB 会代表我们为批量的所有文档生成唯一的 id。

### 句法

**以下是使用 PouchDB 的db.bulkDocs()**方法的语法。您可以将要在 PouchDB 中创建的所有文档存储在一个数组中，并将其作为参数传递给此方法。除此之外，该方法还接受回调（可选）函数作为参数。

```
db.bulkDocs(docs, [options], [callback])

```

### 例子

**以下是使用db.bulkDocs()**方法在 PouchDB 中创建多个文档的示例。**我们创建的文档应该是 JSON 格式，一组由逗号（ ,**）分隔并括在大括号（**{}** ）内的键值对。

```
//Requiring the package
var PouchDB = require('PouchDB');

//Creating the database object
var db = new PouchDB('my_database');

//Preparing the documents array
doc1 = {_id: '001', name: 'Ram', age: 23, Designation: 'Programmer'}
doc2 = {_id: '002', name: 'Robert', age: 24, Designation: 'Programmer'}
doc3 = {_id: '003', name: 'Rahim', age: 25, Designation: 'Programmer'}
docs = [doc1, doc2, doc3]

//Inserting Documents
db.bulkDocs(docs, function(err, response) {
   if (err) {
      return console.log(err);
   } else {
      console.log("Documents created Successfully");
   }
});

```

**将以上代码保存在名为Create_Batch.js**的文件中。打开命令提示符并使用**节点**执行 JavaScript 文件，如下所示。

```
C:\PouchDB_Examples >node Create_Batch.js

```

**这将在本地存储的名为my_database 的**PouchDB 数据库中创建给定文档。将显示以下消息。

```
Documents created Successfully

```

## 在远程数据库中插入批次

您可以在远程存储在服务器 (CouchDB) 上的数据库中插入文档数组。

为此，您需要传递我们要在 CouchDB 中创建文档的数据库的路径，而不是数据库名称。

### 例子

假设CouchDB服务器中有一个名为**my_database的数据库。****然后，如果您使用 URL http://127.0.0.1:5984/_utils/index.html**验证 CouchDB 中的数据库列表，您将获得以下屏幕截图。

![在远程数据库中插入批次](img/407a6ae3146c4d9cc9b918680cd8b1ba.png)

**以下是在名为my_database**的数据库中插入文档数组的示例，该数据库保存在 CouchDB 服务器中。

```
//Requiring the package
var PouchDB = require('PouchDB');

//Creating the database object
var db = new PouchDB('http://localhost:5984/my_database');

//Preparing the documents array

doc1 = {_id: '001', name: 'Ram', age: 23, Designation: 'Programmer'}
doc2 = {_id: '002', name: 'Robert', age: 24, Designation: 'Programmer'}
doc3 = {_id: '003', name: 'Rahim', age: 25, Designation: 'Programmer'}

docs = [doc1, doc2, doc3]

//Inserting Documents
db.bulkDocs(docs, function(err, response) {
   if (err) {
      return console.log(err);
   } else {
      console.log("Documents created Successfully");
   }
});

```

将以上代码保存在名为**Remote_Create_Batch.js**的文件中。打开命令提示符并使用**节点**执行 JavaScript 文件，如下所示。

```
C:\PouchDB_Examples >node Remote_Create_Batch.js

```

**这将在名为my_database**的 PouchDB 数据库中创建给定文档，该数据库存储在 CouchDB 中。将显示以下消息。

```
Document created Successfully

```

### 确认

执行完上述程序后，如果再次访问my_database **，**可以观察到创建的文档，如下图所示。

![插入批量验证](img/065da8616ef627f81e0a0a2e96ba739e.png)