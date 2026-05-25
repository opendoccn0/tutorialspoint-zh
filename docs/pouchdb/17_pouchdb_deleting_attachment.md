# PouchDB - 删除附件

* * *

**您可以使用removeAttachment()**方法从PouchDB中删除附件。

### 句法

**以下是removeAttachment()**方法的语法。对于此方法，我们必须传递文档 id、附件 id 和 _rev 值。此方法还接受可选的回调函数。

```
db.removeAttachment ( docId, attachmentId, rev, [callback] );

```

### 例子

假设 PouchDB 中有一个 id 为**001**的文档，其中包含员工的 id、姓名、年龄、职称以及附件，如下所示。

```
{ 
   name: 'Raju',
   age: 23,
   designation: 'Designer',
   _attachments: { 
      'att_1.txt': { 
         content_type: 'text/plain',
         digest: 'md5-k7iFrf4NoInN9jSQT9WfcQ==',
         data: 'AA==' 
      } 
   },
   _id: '001',
   _rev: '2-cdec6c9f45ddbee7d456945654742d43' 
}

```

**以下是使用removeAttachment()**方法删除存储在PouchDB中的文档**001**的附件的示例。

 **```
//Requiring the package
var PouchDB = require('PouchDB');

//Creating the database object
var db = new PouchDB('my');
db.removeAttachment('001', 'att_1.txt', '2-cdec6c9f45ddbee7d456945654742d43', 
   function(err, res) {
   if (err) {
      return console.log(err);
   } else {
      console.log(res+"Attachment Deleted successfully")
   }
});

```

将以上代码保存在名为**“Remove_Attachment.js”**的文件中。打开命令提示符并使用**节点**执行 JavaScript 文件，如下所示。

```
C:\PouchDB_Examples >node Remove_Attachment.js

```

这将删除文档的附件并在控制台上显示一条消息，如下所示。

```
Attachment deleted successfully

```

删除后，可以通过执行以下代码来验证文档内容。

```
//Requiring the package
var PouchDB = require('PouchDB');

//Creating the database object
var db = new PouchDB('my_d');

//Reading the Document
db.get('001',{attachments: true}, function(err, doc) {
   if (err) {
      return console.log(err);
   } else {
      console.log(doc);
   }
});

```

将此代码保存为**read.js**并执行它。执行时会得到删除附件后的文档内容，如下图。

```
{ 
   name: 'Raju',
   age: 23,
   designation: 'Designer',
   _id: '001',
   _rev: '3-da775487a6ed0495f2e49c543384f8e8' 
}

```

## 从远程文档中删除附件

您可以删除远程存储在服务器 (CouchDB) 上的数据库中现有文档的附件。

为此，您需要传递 CouchDB 中数据库的路径（而不是数据库名称），其中包含要读取的文档。

### 例子

假设CouchDB服务器中有一个名为**my_database的数据库。****然后，如果您使用 URL http://127.0.0.1:5984/_utils/index.html**验证 CouchDB 中的数据库列表，您将获得以下屏幕截图。

![从远程文档中删除附件](img/1fa2638e2dea57c8877ed803bb4aeeb3.png)

**如果您选择名为my_database**的数据库，您可以查看其内容，如下所示。

![删除附件数据库](img/60ddbbc499f84fa1cadd58c08c4af115.png)

假设该文档中有一个附件，如下所示。

![删除附件](img/cb66983c40e213dabe728bc33d28c719.png)

以下是删除存储在 CouchDB 服务器中名为**my_database 的**数据库中存在的文档**001**的上述附件的示例。

 **```
//Requiring the package 
var PouchDB = require('PouchDB');

//Creating the database object 
var db = new PouchDB('http://localhost:5984/my_database');

db.removeAttachment('001', 'att_1.txt', '2-049f1c4ffa54576ec0947b65e34de423', 
   function(err, res) { 
   if (err) { 
      return console.log(err); 
   } else { 
      console.log(res+"Attachment Deleted successfully") 
   } 
});

```

将以上代码保存在名为**Remote_Delete_Attachment.js**的文件中。打开命令提示符并使用**节点**执行 JavaScript 文件，如下所示。

```
C:\PouchDB_Examples >node Remote_Delete_Attachment.js

```

这将删除现有附件并显示以下消息。

```
Attachment Deleted successfully

```

如果您再次访问该文档，您会发现附件已被删除，如以下屏幕截图所示。

![附件已删除](img/725972e325c4d9c13d8ea38d5d8c2a12.png)****