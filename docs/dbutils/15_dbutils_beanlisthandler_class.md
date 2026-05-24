# BeanListHandler 类

* * *

org.apache.commons.dbutils.BeanListHandler是 ResultSetHandler 接口**的**实现，负责将 ResultSet 行转换为 Java Bean 列表。这个类是线程安全的。

## 类别声明

以下是 org.apache.commons.dbutils.BeanListHandler 类的声明 -

```
public class BeanListHandler<T>
   extends Object implements ResultSetHandler<List<T>>

```

## 用法

*   **步骤 1** - 创建一个连接对象。

*   **步骤 2** - 获取 ResultSetHandler 的实现作为 BeanListHandler 对象。

*   **步骤 3** - 将 resultSetHandler 传递给 QueryRunner 对象，并进行数据库操作。

## 例子

以下示例将演示如何使用 BeanListHandler 类读取记录列表。我们将读取Employees 表中的可用记录并将它们映射到Employee bean 列表。

## 句法

```
List<Employee> empList = queryRunner.query(conn, "SELECT * FROM employees", resultHandler);      

```

在哪里，

*   **resultHandler** - BeanListHandler 对象将结果集映射到 Employee 对象列表。

*   **queryRunner** - QueryRunner 对象从数据库读取员工对象。

为了理解上述与 DBUtils 相关的概念，让我们编写一个运行读取查询的示例。为了编写我们的示例，让我们创建一个示例应用程序。

| 步 | 描述 |
| 1 | [更新在DBUtils - 第一个应用程序](/dbutils/dbutils_first_application.htm)一章下创建的文件*MainApp.java*。 |
| 2 | 如下所述编译并运行应用程序。 |

**以下是Employee.java**的内容。

```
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

**以下是MainApp.java**文件的内容。

```
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;
import java.util.List;

import org.apache.commons.dbutils.DbUtils;
import org.apache.commons.dbutils.QueryRunner;
import org.apache.commons.dbutils.ResultSetHandler;
import org.apache.commons.dbutils.handlers.BeanListHandler;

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

      //Step 3: Create a ResultSet Handler to handle List of Employee Beans
      ResultSetHandler<List<Employee>> resultHandler = new BeanListHandler<Employee>(Employee.class);

      try {
         List<Employee> empList = queryRunner.query(conn, "SELECT * FROM employees", resultHandler);
         for(Employee emp: empList ) {
            //Display values
            System.out.print("ID: " + emp.getId());
            System.out.print(", Age: " + emp.getAge());
            System.out.print(", First: " + emp.getFirst());
            System.out.println(", Last: " + emp.getLast());
         }           
      } finally {
         DbUtils.close(conn);
      }        
   }
}

```

创建完源文件后，让我们运行该应用程序。如果您的应用程序一切正常，它将打印以下消息。

```
ID: 100, Age: 18, First: Zara, Last: Ali
ID: 101, Age: 25, First: Mahnaz, Last: Fatma
ID: 102, Age: 30, First: Zaid, Last: Khan
ID: 103, Age: 28, First: Sumit, Last: Mittal

```