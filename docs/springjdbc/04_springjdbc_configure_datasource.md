# Spring JDBC - 配置数据源

* * *

让我们在数据库**TEST**中创建一个数据库表**Student**。我假设您正在使用 MySQL 数据库，如果您使用任何其他数据库，那么您可以相应地更改 DDL 和 SQL 查询。

 **```
CREATE TABLE Student(
   ID   INT NOT NULL AUTO_INCREMENT,
   NAME VARCHAR(20) NOT NULL,
   AGE  INT NOT NULL,
   PRIMARY KEY (ID)
);

```

现在我们需要向 JDBC 模板提供数据源，以便它可以配置自身以获取数据库访问。您可以使用如下所示的一段代码在 XML 文件中配置数据源 -

```
<bean id = "dataSource"
class = "org.springframework.jdbc.datasource.DriverManagerDataSource">
   <property name = "driverClassName" value = "com.mysql.cj.jdbc.Driver"/>
   <property name = "url" value = "jdbc:mysql://localhost:3306/TEST"/>
   <property name = "username" value = "root"/>
   <property name = "password" value = "admin"/>
</bean>

```

在下一章中，我们将使用配置的数据库编写第一个应用程序。**