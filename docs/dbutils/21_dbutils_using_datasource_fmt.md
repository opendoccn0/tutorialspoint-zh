# Apache Commons DBUtils - 使用数据源

到目前为止，我们在使用 `QueryRunner` 时已经使用了连接对象。我们还可以无缝地使用数据源。以下示例将演示如何在 `QueryRunner` 和数据源的帮助下使用读取查询读取记录。我们将从员工表中读取一条记录。

## 句法

```sql
QueryRunner queryRunner = new QueryRunner( dataSource );
Employee emp = queryRunner.query("SELECT * FROM employees WHERE first=?", resultHandler, "Sumit");
```

在哪里，

*   `dataSource` - 配置的数据源对象。
*   `resultHandler` - `ResultSetHandler` 对象将结果集映射到 `Employee` 对象。
*   `queryRunner` - `QueryRunner` 对象从数据库读取员工对象。

为了理解上述与 `DBUtils` 相关的概念，让我们编写一个运行读取查询的示例。为了编写我们的示例，让我们创建一个示例应用程序。

| 步 | 描述 |
| --- | --- |
| 1 | [更新在DBUtils - 第一个应用程序](/dbutils/dbutils_first_application.htm)一章下创建的文件`MainApp.java`。 |
| 2 | 如下所述编译并运行应用程序。 |

`Employee.java`的内容。

```java
public class Employee {
   private int id;
   private int age;
   private String first;
   private String last;
   public int getId() {
      return id;
   }
   public void setId(int id) {
      this.id = id;
   }
   public int getAge() {
      return age;
   }
   public void setAge(int age) {
      this.age = age;
   }
   public String getFirst() {
      return first;
   }
   public void setFirst(String first) {
      this.first = first;
   }
   public String getLast() {
      return last;
   }
   public void setLast(String last) {
      this.last = last;
   }
}
```

`CustomDatasource.java`的内容。

```java
import javax.sql.DataSource;
import org.apache.commons.dbcp2.BasicDataSource;

public class CustomDataSource {
   // JDBC driver name and database URL
   static final String JDBC_DRIVER = "com.mysql.jdbc.Driver";  
   static final String DB_URL = "jdbc:mysql://localhost:3306/emp";

   //  Database credentials
   static final String USER = "root";
   static final String PASS = "admin";
   private static DataSource datasource;
   private static final BasicDataSource basicDataSource;

   static {
      basicDataSource = new BasicDataSource();
      basicDataSource.setDriverClassName(JDBC_DRIVER);
      basicDataSource.setUsername(USER);
      basicDataSource.setPassword(PASS);
      basicDataSource.setUrl(DB_URL);
   }

   public static DataSource getInstance() {
      return basicDataSource;
   }
}
```

`MainApp.java`文件的内容。

```java
import java.sql.SQLException;

import org.apache.commons.dbutils.QueryRunner;
import org.apache.commons.dbutils.ResultSetHandler;
import org.apache.commons.dbutils.handlers.BeanHandler;

public class MainApp {
   public static void main(String[] args) throws SQLException {
      DbUtils.loadDriver(JDBC_DRIVER);
      QueryRunner run = new QueryRunner(CustomDataSource.getInstance());
      ResultSetHandler<Employee> resultHandler = new BeanHandler<Employee>(Employee.class);

      Employee emp = queryRunner.query("SELECT * FROM employees WHERE id=?",
         resultHandler, 103);

      //Display values
      System.out.print("ID: " + emp.getId());
      System.out.print(", Age: " + emp.getAge());
      System.out.print(", First: " + emp.getFirst());
      System.out.println(", Last: " + emp.getLast());
   }
}
```

创建完源文件后，让我们运行该应用程序。如果您的应用程序一切正常，它将打印以下消息。

```
ID: 103, Age: 33, First: Sumit, Last: Mittal
```