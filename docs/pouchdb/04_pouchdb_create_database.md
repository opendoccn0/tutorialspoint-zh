# PouchDB - 创建数据库

* * *

您可以使用 PouchDB 构造函数在 PouchDB 中创建数据库。

### 句法

以下是使用 PouchDB 构造函数的语法。为此，您需要将数据库的名称作为参数传递。

```
new PouchDB(Database_name)

```

### 例子

**要使用Node**在 PouchDB 中创建数据库，首先需要使用**require()**方法来引用 PouchDB 包，然后就可以创建数据库，如下例所示。

```
//Requiring the package
var PouchDB = require('PouchDB');

//Creating the database object
var db = new PouchDB('my_database');
console.log ("Database created Successfully.");

```

将以上代码保存在名为**Create_Database.js**的文件中。打开命令提示符并使用**节点**执行 JavaScript 文件，如下所示。

```
C:\PouchDB_Examples>node Create_Database.js

```

这将在本地创建一个数据库（您可以看到当前目录中的文件夹），并显示以下消息。

```
Database created Successfully.

```