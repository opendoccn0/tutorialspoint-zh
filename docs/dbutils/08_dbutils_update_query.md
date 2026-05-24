# Apache Commons DBUtils - 更新查询

* * *

以下示例将演示如何在 DBUtils 的帮助下使用更新查询来更新记录。我们将更新员工表中的一条记录。

## 句法

更新查询的语法如下 -

```
String updateQuery = "UPDATE employees SET age=? WHERE id=?";
int updatedRecords = queryRunner.update(conn, updateQuery, 33,104);

```

在哪里，

*   **updateQuery** - 更新具有占位符的查询。

*   **queryRunner** - QueryRunner 对象更新数据库中的员工对象。

为了理解上述与 DBUtils 相关的概念，让我们编写一个运行更新查询的示例。为了编写我们的示例，让我们创建一个示例应用程序。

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

import org.apache.commons.dbutils.DbUtils;
import org.apache.commons.dbutils.QueryRunner;

public class MainApp {
   // JDBC driver name and database URL
   static final String JDBC_DRIVER = "com.mysql.jdbc.Driver";
   static final String DB_URL = "jdbc:mysql://localhost:3306/emp";

   // Database credentials
   static final String USER = "root";
   static final String PASS = "admin";
   public static void main(String[] args) throws SQLException {
      Connection conn = null;
      QueryRunner queryRunner = new QueryRunner();
      DbUtils.loadDriver(JDBC_DRIVER);
      conn = DriverManager.getConnection(DB_URL, USER, PASS);
      try {
         int updatedRecords = queryRunner.update(conn,
            "UPDATE employees SET age=? WHERE id=?", 33,104);
         System.out.println(updatedRecords + " record(s) updated.");
      } finally {
         DbUtils.close(conn);
      }
   }
}

```

创建完源文件后，让我们运行该应用程序。如果您的应用程序一切正常，它将打印以下消息 -

```
1 record(s) updated.

```