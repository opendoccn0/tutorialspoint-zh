# Laravel - 使用数据库

Laravel 使数据库处理变得非常容易。Laravel 目前支持以下 4 个数据库 -

*   MySQL
*   Postgres
*   SQLite
*   SQL服务器

可以使用原始 SQL、流畅的查询生成器和 Eloquent ORM 来触发对数据库的查询。为了理解 Laravel 的所有 CRUD（创建、读取、更新、删除）操作，我们将使用简单的学生管理系统。

## 连接到数据库

在`config/database.php`文件中配置数据库，并在 MySQL 中创建大学数据库，其结构如下表所示。

**数据库：学院**

**表：学生**

| 列名 | 列数据类型 | 额外的 |
| --- | --- | --- |
| ID | 整数(11) | 主键&#124; 自动递增 |
| 姓名 | varchar(25) |  |

我们将了解如何使用 Laravel 在学生表中添加、删除、更新和检索数据库中的记录。

| 先生。 | 记录及说明 |
| --- | --- |
| 1 | [插入记录](/laravel/insert_records.htm)我们可以使用带有`insert`方法的数据库外观来插入记录。 |
| 2 | [检索记录](/laravel/retrieve_records.htm)配置数据库后，我们可以使用数据库门面和`select`方法检索记录。 |
| 3 | [更新记录](/laravel/update_records.htm)我们可以使用带有`update`方法的数据库外观来更新记录。 |
| 4 | [删除记录](/laravel/delete_records.htm)我们可以使用 DB Facade 的`delete`方法删除记录。 |