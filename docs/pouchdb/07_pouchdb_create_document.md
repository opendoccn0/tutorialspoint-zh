# PouchDB - 创建文档

* * *

**您可以使用db.put()**方法在 PouchDB 中创建文档。

### 句法

以下是使用 PouchDB 的 db.put() 方法的语法。您可以将要在 PouchDB 中创建的文档存储在变量中，并作为参数传递给此方法。此外，该方法还接受回调（可选）函数作为参数。

```
db.put(document, callback)

```

### 例子

**以下是使用put()**方法在 PouchDB 中创建文档的示例。**我们创建的文档应该是 JSON 格式，一组由逗号 ( ,** ) 分隔并括在大括号 ( **{}** ) 内的键值对。

```
//Requiring the package
var PouchDB = require('PouchDB');

//Creating the database object
var db = new PouchDB('my_database');

//Preparing the document
doc = {
   _id : '001',
   name: 'Raju',
   age : 23,
   designation : 'Designer'
   }
//Inserting Document
db.put(doc, function(err, response) {
   if (err) {
      return console.log(err);
   } else {
      console.log("Document created Successfully");
   }
});

```

**将以上代码保存在名为Create_Document.js**的文件中。打开命令提示符并使用**节点**执行 JavaScript 文件，如下所示。

```
C:\PouchDB_Examples >node Create_Document.js

```

**这将在名为my_database**的 PouchDB 数据库中创建给定文档，该数据库存储在本地，并显示以下消息。

```
Document created Successfully

```

## 在远程数据库中插入文档

您还可以在远程存储在服务器上的数据库 (CouchDB) 中插入文档。

为此，您需要传递要在 CouchDB 中创建文档的数据库的路径，而不是数据库名称。

### 例子

假设CouchDB服务器中有一个名为**my_database的数据库。****然后，如果您使用 URL http://127.0.0.1:5984/_utils/index.html**验证 CouchDB 中的数据库列表，您将获得以下屏幕截图。

![在远程数据库中插入文档](img/aa31e49ac06c60c13cad165e47678c1b.png)

现在，如果单击名为**my_database**的数据库，您将发现一个空数据库，如以下屏幕截图所示。

![空数据库](img/d27e23683a736ccb36ced9f897f18691.png)

以下是在 CouchDB 服务器中保存的名为**my_database**的数据库中插入文档的示例。

```
//Requiring the package
var PouchDB = require('PouchDB');

//Creating the database object
var db = new PouchDB('http://localhost:5984/my_database');

//Preparing the document
doc = {
   _id : '001',
   name: 'Raju',
   age : 23,
   designation : 'Designer'
   }
//Inserting Document
db.put(doc, function(err, response) {
   if (err) {
      return console.log(err);
   } else {
      console.log("Document created Successfully");
   }
});

```

将以上代码保存在名为**Remote_Create_Document.js**的文件中。打开命令提示符并使用**节点**执行 JavaScript 文件，如下所示。

```
C:\PouchDB_Examples >node Remote_Create_Document.js

```

**这将在名为my_database**的 PouchDB 数据库中创建给定文档，该数据库存储在 CouchDB 中，并显示以下消息。

```
Document created Successfully

```

### 确认

执行完上述程序后，如果再次访问my_database **，**可以观察到创建的文档，如下图所示。

![远程数据库验证](img/f20ad657746a9bf8eeaf88598762b094.png)