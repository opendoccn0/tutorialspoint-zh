# Peewee - 使用 MySQL

* * *

前面提到，Peewee 通过**MySQLDatabase**类支持 MySQL 数据库。然而，与 SQLite 数据库不同，Peewee 无法创建**MySql**数据库。您需要手动创建它或使用 DB-API 兼容模块的功能（例如**pymysql ）**。

首先，您的计算机上应该安装有 MySQL 服务器。它可以是从 https://dev.mysql.com/downloads/installer/ 安装的独立 MySQL 服务器[。](https://dev.mysql.com/downloads/installer/.)

您还可以使用与 MySQL 捆绑在一起的 Apache（例如从[https://www.apachefriends.org/download.html](https://www.apachefriends.org/download.html)下载并安装的 XAMPP ）。

接下来，我们安装 pymysql 模块、DB-API 兼容的 Python 驱动程序。

```
pip install pymysql

```

创建一个名为 mydatabase 的新数据库。我们将使用XAMPP 中提供的**phpmyadmin**界面。

![我的数据库](img/7502b88b65f7ad1fbae88c63496ce9b3.png)

如果您选择以编程方式创建数据库，请使用以下 Python 脚本 -

```
import pymysql

conn = pymysql.connect(host='localhost', user='root', password='')
conn.cursor().execute('CREATE DATABASE mydatabase')
conn.close()

```

在服务器上创建数据库后，我们现在可以声明一个模型，从而在其中创建一个映射表。

MySQLDatabase 对象需要服务器凭据，例如主机、端口、用户名和密码。

```
from peewee import *
db = MySQLDatabase('mydatabase', host='localhost', port=3306, user='root', password='')
class MyUser (Model):
   name=TextField()
   city=TextField(constraints=[SQL("DEFAULT 'Mumbai'")])
   age=IntegerField()
   class Meta:
      database=db
      db_table='MyUser'
db.connect()
db.create_tables([MyUser])

```

Phpmyadmin Web 界面现在显示已创建的 myuser 表。

![PHP 我的管理员](img/e7ec546bfa24580654a923b2301d8d43.png)