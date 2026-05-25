# PouchDB - 数据库信息

* * *

**您可以使用名为info()**的方法获取有关数据库的基本信息

 **### 句法

**以下是使用 PouchDB 的info()**方法的语法。该方法接受回调函数。

```
db.info([callback])

```

### 例子

**以下是使用info()**方法检索数据库信息的示例。**在这里，我们显示名为my_database**的数据库的信息。如果出现错误，错误将显示在控制台上。

```
//Requiring the package
var PouchDB = require('PouchDB');

//Creating the database object
var db = new PouchDB('my_database');

//Database information
db.info(function(err, info) {
   if (err) {
      return console.log(err);
   } else {
      console.log(info);
   }
});

```

将以上代码保存在名为**Database_info.js**的文件中。打开命令提示符并使用**节点**执行 JavaScript 文件，如下所示。

```
C:\PouchDB_Examples>node Database_info.js

```

这将显示指定数据库的信息，如下所示。

```
{ 
   doc_count: 0,
   update_seq: 0,
   backend_adapter: 'LevelDOWN',
   db_name: 'my_database',
   auto_compaction: false,
   adapter: 'leveldb' 
}

```

## 远程数据库信息

以同样的方式，您可以获取远程保存在服务器上的数据库（CouchDB）的信息。为此，您需要传递 CouchDB 中所需数据库的路径，而不是数据库名称。

### 例子

以下是检索 CouchDB 服务器中保存的数据库信息的示例。**此代码为您提供名为my_database**的数据库的信息。

```
//Requiring the package
var PouchDB = require('PouchDB');

//Creating the database object
var db = new PouchDB('http://localhost:5984/my_database');

//Database information
db.info(function(err, info) {
   if (err) {
      return console.log(err);
   } else {
      console.log(info);
   }
});

```

将以上代码保存在名为**Database_ Remote_info.js**的文件中。打开命令提示符并使用**节点**执行 JavaScript 文件，如下所示。

```
C:\PouchDB_Examples>node Database_Remote_info.js

```

这将显示指定数据库的信息，如下所示。

```
{ 
   db_name: 'my_database', 
   doc_count: 0, 
   doc_del_count: 0, 
   update_seq: 0, 
   purge_seq: 0, 
   compact_running: false, 
   disk_size: 79, 
   data_size: 0, 
   instance_start_time: '1458209191708486', 
   disk_format_version: 6, 
   committed_update_seq: 0, 
   host: 'http://localhost:5984/my_database/', 
   auto_compaction: false, 
   adapter: 'http' 
}

```**