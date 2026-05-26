# Phalcon - 数据库连接

在本章中，我们将讨论与 `Phalcon` 相关的数据库连接。

## 数据库的创建和设计

我们将专注于为博客创建一个数据库，该数据库根据用户的条目维护帖子和类别。

数据库名称：`blog-tutorial`

用于创建数据库的查询：

```sql
drop database blog-tutorial (if exists) 
create database blog-tutorial
```

创建数据库后，将列出该数据库，如下图所示。

![数据库](img/8b9178b2f11bc350695f752dea597650.png)

`Phalcon` 使用命令来创建`模型`、`控制器`甚至项目。让我们看看它是如何工作的。

**步骤 1** - 创建一个名为 `blog-tutorial` 的项目。

![项目名](img/fe99274dfb089140bf86c14ffc3da20c.png)

**步骤 2** - 配置连接到我们为管理博客创建的数据库的 Web 应用程序。

```php
<?php  
return new \Phalcon\Config (array ( 
   'database' => array ( 
      'adapter'  => 'Mysql', 
      'host'     => 'localhost', 
      'username' => 'root', 
      // 'dbname'   => 'blog_tutorial', 
      'password' => '', 
      'name'     => 'blog_tutorial', 
   ), 
   'application' => array ( 
      'controllersDir' => __DIR__ . '/../../app/controllers/', 
      'modelsDir'      => __DIR__ . '/../../app/models/', 
      'viewsDir'       => __DIR__ . '/../../app/views/', 
      'baseUri'        => '/blog-tutorial/', 
   ) 
));
```