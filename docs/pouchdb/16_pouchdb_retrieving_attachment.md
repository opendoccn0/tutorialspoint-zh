# PouchDB - 检索附件

* * *

**您可以使用getAttachment()**方法从 PouchDB 检索附件。此方法始终返回 blob 或缓冲区对象。

### 句法

**以下是getAttachment()**的语法。对于此方法，我们必须传递文档 id 和附件 id。此方法还接受可选的回调函数。

```
db.getAttachment( docId, attachmentId, [callback] );

```

### 例子

**以下是使用getAttachment()**方法检索存储在 PouchDB 中的文档附件的示例。使用此代码，我们尝试从文档**001检索附件****att_1.txt**。

 **```
//Requiring the package
var PouchDB = require('PouchDB');

//Creating the database object
var db = new PouchDB('my_database');

//Retrieving an attachment from a document
db.getAttachment('001', 'att_1.txt', function(err, blob_buffer) {
   if (err) {
      return console.log(err);
   } else {
      console.log(blob_buffer);
   }
});

```

将以上代码保存在名为**Retrieve_Attachment.js**的文件中。打开命令提示符并使用**节点**执行 JavaScript 文件，如下所示。

```
C:\PouchDB_Examples >node Retrieve_Attachment.js

```

这将检索文档的附件并显示在控制台上，如下所示。

```
<Buffer 00>

```

## 从远程文档检索附件

您还可以检索远程存储在服务器 (CouchDB) 上的数据库中现有文档的附件。

为此，您需要传递 CouchDB 中数据库的路径（而不是数据库名称），其中包含要读取的文档。

### 例子

假设CouchDB服务器中有一个名为**my_database的数据库。****然后，如果您使用 URL http://127.0.0.1:5984/_utils/index.html**验证 CouchDB 中的数据库列表，您将获得以下屏幕截图。

![从远程文档检索附件](img/5ddbc7570824e0047f5467ec92fe79a6.png)

**如果您选择名为my_database**的数据库，您可以查看其内容，如下所示。

![检索附件](img/89881122034c30f436bb10eb8f6462e6.png)

假设该文档中有一个附件，如下所示。

![依恋](img/1ef8846238bfbab9f9d385de9c5c1089.png)

**以下是检索名为my_database 的**数据库中存在的文档**001**的附件的示例，该数据库存储在 CouchDB 服务器中。

 **```
//Requiring the package 
var PouchDB = require('PouchDB');

//Creating the database object 
var db = new PouchDB('http://localhost:5984/my_database');

//Retrieving an attachment from a document 
db.getAttachment('001', 'att_1.txt', function(err, blob_buffer) { 
   if (err) { 
      return console.log(err); 
   } else { 
      console.log(blob_buffer); 
   } 
});

```

将上述代码保存在名为**Remote_Retrieve_Attachment.js**的文件中。打开命令提示符并使用**节点**执行 JavaScript 文件，如下所示。

```
C:\PouchDB_Examples >node Remote_Retrieve_Attachment.js

```

这将检索文档附件并将其显示在控制台上，如下所示。

```
<Buffer 00>

```****