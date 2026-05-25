# PouchDB - 更新文档

* * *

每当我们在 PouchDB 中创建文档时，都会生成一个新字段**_rev**，它被称为**修订标记**。_rev的值是一个唯一的随机数，每次我们对文档进行更改时，_rev 的值**都会****更改**。

**您可以使用(_rev)**更新 PouchDB 中的现有文档。为此，首先检索我们要更新的文档的**_rev值。**现在，将要更新的内容与检索到的**_rev**值一起放入新文档中，最后使用**put()**方法将该文档插入到 PouchDB 中。

### 例子

假设我们在 PouchDB 中有一个 id 为**001**的文档，其中包含一个人的详细信息。为了更新此文档，我们应该知道其修订号。因此，要检索文档的内容，请使用以下代码。

```
//Requiring the package
var PouchDB = require('PouchDB');

//Creating the database object
var db = new PouchDB('my_database');

//Reading the contents of a Document
db.get('001', function(err, doc) {
   if (err) {
      return console.log(err);
   } else {
      console.log(doc);
   }
});

```

执行上述代码后，您将收到以下输出。

```
{
   _id: '001',
   _rev: '3-552920d1ca372986fad7b996ce365f5d',
   name: 'Raju',
   age: 23,
   designation: 'Designer' 
}

```

现在，使用**_rev**您可以将键“ **age** ”的值更新为 26，如以下代码所示。

```
//Requiring the package
var PouchDB = require('PouchDB');

//Creating the database object
var db = new PouchDB('my_database');

//Preparing the document for update
doc = {
   age: 26,
   _rev: '3-552920d1ca372986fad7b996ce365f5d',
   }

//Inserting Document
db.put(doc);

//Reading the contents of a Document
db.get('001', function(err, doc) {
   if (err) {
      return console.log(err);
   } else {
      console.log(doc);
   }
});

```

将以上代码保存在名为**Update_Document.js**的文件中。打开命令提示符并使用**节点**执行 JavaScript 文件，如下所示。

```
C:\Pouch_Examples>node Update_Document.js

```

**这将更新本地存储的名为my_database 的**数据库中存在的给定文档的内容。控制台上显示以下消息。

```
{ 
   name: 'Raju',
   age: 26,
   designation: 'Designer',
   _id: '001',
   _rev: '2-61b523ccdc4e41a8435bdffbb057a7a5' 
}

```

## 更新远程数据库中的文档

您还可以更新远程存储在服务器 (CouchDB) 上的数据库中的现有文档。

为此，您需要传递 CouchDB 中数据库的路径（而不是数据库名称），其中包含要更新的文档。

### 例子

假设CouchDB服务器中有一个名为**my_database的数据库。****然后，如果您使用 URL http://127.0.0.1:5984/_utils/index.html**验证 CouchDB 中的数据库列表，您将获得以下屏幕截图。

![更新远程数据库中的文档](img/c74c62b97a0caed5eaae6e64beead9a4.png)

**通过单击名为my_database**的数据库，您可以看到以下屏幕截图。**在这里，您可以观察到该数据库包含 id 为001**的文档。

![更新数据库](img/98cfc64cf8e677f192229f99dedb4955.png)

以下是更新存储在 CouchDB 服务器中名为**my_database 的**数据库中存在的id 为“ **001** ”的文档的年龄的示例。

 **```
//Requiring the package
var PouchDB = require('PouchDB');

//Creating the database object
var db = new PouchDB('http://localhost:5984/my_database');

//Preparing the document for update
doc = {
   age: 26,
   _rev: '3-552920d1ca372986fad7b996ce365f5d',
   }

//Inserting Document
db.put(doc);

//Reading the contents of a Document
db.get('001', function(err, doc) {
   if (err) {
      return console.log(err);
   } else {
      console.log(doc);
   }
});   

```

将以上代码保存在名为**Remote_Update_Document.js**的文件中。打开命令提示符并使用**节点**执行 JavaScript 文件，如下所示。

```
C:\PouchDB_Examples >node Remote_Update_Document.js

```

这将更新存储在 CouchDB 中名为**my_database**的数据库中存在的给定文档的内容。控制台上显示以下消息。

```
{
   _id: '001',
   _rev: '2-b9640bffbce582c94308905eed8bb545',
   name: 'Raju',
   age: 26,
   designation: 'Designer' 
}

```**