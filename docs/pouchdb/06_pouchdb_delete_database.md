# PouchDB - 删除数据库

* * *

**您可以使用db.destroy()**方法删除 PouchDB 中的数据库。

### 句法

**以下是使用db.destroy()**方法的语法。该方法接受回调函数作为参数。

```
db.destroy()

```

### 例子

**以下是使用destroy()**方法删除 PouchDB 中数据库的示例。在这里，我们将删除在前面的章节中创建的名为**my_database**的数据库。

```
//Requiring the package
var PouchDB = require('PouchDB');

//Creating the database object
var db = new PouchDB('my_database');

//deleting database
db.destroy(function (err, response) {
   if (err) {
      return console.log(err);
   } else {
      console.log ("Database Deleted”);
   }
});

```

将以上代码保存在名为**Delete_Database.js 的文件中。**打开命令提示符并使用**节点**执行 JavaScript 文件，如下所示。

```
C:\PouchDB_Examples >node Delete_Database.js

```

**这将删除本地存储的名为my_database**的数据库，并显示以下消息。

```
Database Deleted

```

## 删除远程数据库

以同样的方式，您可以删除远程存储在服务器上的数据库（CouchDB）。

为此，您需要在 CouchDB 中传递需要删除的数据库的路径，而不是数据库名称。

### 例子

假设CouchDB服务器中有一个名为**my_database的数据库。****然后，如果您使用 URL http://127.0.0.1:5984/_utils/index.html**验证 CouchDB 中的数据库列表，您将获得以下屏幕截图。

![删除远程数据库](img/d7bc008b08b65596fa0655b7bdf2f726.png)

以下是删除CouchDB 服务器中保存的名为**my_database**的数据库的示例。

```
//Requiring the package
var PouchDB = require('pouchdb');

//Creating the database object
var db = new PouchDB('http://localhost:5984/my_database');

//deleting database
db.destroy(function (err, response) {
   if (err) {
      return console.log(err);
   } else {
      console.log("Database Deleted");
   }
});

```

将以上代码保存在名为**Remote_Database_Delete.js**的文件中。打开命令提示符并使用**节点**执行 JavaScript 文件，如下所示。

```
C:\PouchDB_Examples >Remote_Database_Delete.js

```

这将从 PouchDB 中删除指定的数据库，并显示以下消息。

```
Database Deleted

```

### 确认

执行上述程序后，如果再次访问该URL，您将得到以下屏幕截图。**自从my_database**被删除以来，您在这里只能观察到两个数据库。

![删除数据库验证](img/4b93811c8af70584d3a2cac85303f549.png)