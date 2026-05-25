# Apache Commons DBUtils - BeanHandler 类

`org.apache.commons.dbutils.BeanHandler`是`ResultSetHandler`接口的实现，负责将`ResultSet`的第一个行转换为JavaBean。这个类是线程安全的。

## 类别声明

以下是`org.apache.commons.dbutils.BeanHandler`类的声明：

```java
public class BeanHandler<T>
   extends Object implements ResultSetHandler<T>
```

## 用法

*   **步骤 1** - 创建一个连接对象。
*   **步骤 2** - 获取`ResultSetHandler`的实现作为`BeanHandler`对象。
*   **步骤 3** - 将`resultSetHandler`传递给`QueryRunner`对象，并进行数据库操作。

## 例子

以下示例将演示如何使用`BeanHandler`类读取记录。我们将读取`Employees`表中的可用记录之一并将其映射到`Employee` bean。

### 句法

```java
Employee emp = queryRunner.query(conn, "SELECT * FROM employees WHERE first=?", resultHandler, "Sumit");
```

其中，

*   `resultHandler` - `BeanHandler`对象将结果集映射到`Employee`对象。
*   `queryRunner` - `QueryRunner`对象从数据库读取员工对象。

为了理解上述与DBUtils相关的概念，让我们编写一个运行读取查询的示例。为了编写我们的示例，让我们创建一个示例应用程序。

| 步 | 描述 |
| --- | --- |
| 1 | 更新在[DBUtils - 第一个应用程序](/dbutils/dbutils_first_application.htm)一章下创建的文件`MainApp.java`。 |
| 2 | 如下所述编译并运行应用程序。 |

### Employee.java

以下是`Employee.java`的内容。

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

### MainApp.java

以下是`MainApp.java`文件的内容。

```java
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;

import org.apache.commons.dbutils.DbUtils;
import org.apache.commons.dbutils.QueryRunner;
import org.apache.commons.dbutils.ResultSetHandler;
import org.apache.commons.dbutils.handlers.BeanHandler;

public class MainApp {
   // JDBC driver name and database URL
   static final String JDBC_DRIVER = "com.mysql.jdbc.Driver";  
   static final String DB_URL = "jdbc:mysql://localhost:3306/emp";

   //  Database credentials
   static final String USER = "root";
   static final String PASS = "admin";

   public static void main(String[] args) throws SQLException {
      Connection conn = null;
      QueryRunner queryRunner = new QueryRunner();

      //Step 1: Register JDBC driver
      DbUtils.loadDriver(JDBC_DRIVER);

      //Step 2: Open a connection
      System.out.println("Connecting to database...");
      conn = DriverManager.getConnection(DB_URL, USER, PASS);

      //Step 3: Create a ResultSet Handler to handle Employee Beans
      ResultSetHandler<Employee> resultHandler 
         = new BeanHandler<Employee>(Employee.class);

      try {
         Employee emp = queryRunner.query(conn,
            "SELECT * FROM employees WHERE first=?", resultHandler, "Sumit");
         //Display values
         System.out.print("ID: " + emp.getId());
         System.out.print(", Age: " + emp.getAge());
         System.out.print(", First: " + emp.getFirst());
         System.out.println(", Last: " + emp.getLast());
      } finally {
         DbUtils.close(conn);
      }              
   }
}
```

创建完源文件后，让我们运行该应用程序。如果您的应用程序一切正常，它将打印以下消息。

```
ID: 103, Age: 28, First: Sumit, Last: Mittal
```