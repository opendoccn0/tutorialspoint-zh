# MS SQL Server - 创建数据库

* * *

数据库是表、视图、存储过程、函数、触发器等对象的集合。

在 MS SQL Server 中，有两种类型的数据库可用。

*   系统数据库
*   用户数据库

## 系统数据库

当我们安装 MS SQL Server 时，系统数据库会自动创建。以下是系统数据库列表 -

*   `master`
*   `model`
*   `msdb`
*   `tempdb`
*   `resource`（2005年版本引入）
*   `distribution`（仅用于复制功能）

## 用户数据库

用户数据库由用户（有权创建数据库的管理员、开发人员和测试人员）创建。

以下方法用于创建用户数据库。

## 方法 1 – 使用 T-SQL 脚本或恢复数据库

以下是在 MS SQL Server 中创建数据库的基本语法。

```
Create database <yourdatabasename>
```

或者

```
Restore Database <Your database name> from disk = '<Backup file location + file name>
```

### 例子

要创建名为“Testdb”的数据库，请运行以下查询。

```
Create database Testdb
```

或者

```
Restore database Testdb from disk = 'D:\Backup\Testdb_full_backup.bak'
```

**注意**- `D:\backup` 是备份文件的位置，`Testdb_full_backup.bak` 是备份文件名

## 方法 2 – 使用 SQL Server Management Studio

连接到 SQL Server 实例并右键单击数据库文件夹。单击新数据库，将出现以下屏幕。

![新数据库](img/49a9c5f33670729097927761504d23fc.png)

在数据库名称字段中输入您的数据库名称（示例：创建名为“Testdb”的数据库），然后单击“确定”。将创建 `Testdb` 数据库，如以下快照所示。

![创建数据库](img/5a5ed1d8ac0beb0816ce690ace57c977.png)