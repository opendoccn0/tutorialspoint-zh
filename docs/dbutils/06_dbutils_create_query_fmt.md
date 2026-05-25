# Apache Commons DBUtils - 创建查询

以下示例将演示如何在 DBUtils 的帮助下使用插入查询创建记录。我们将在员工表中插入一条记录。

## 句法

创建查询的语法如下 -

```
String insertQuery ="INSERT INTO employees(id,age,first,last) VALUES (?,?,?,?)";
int insertedRecords = queryRunner.update(conn, insertQuery,104,30, "Sohan","Kumar");
```

其中，

*   `insertQuery` - 插入具有占位符的查询。
*   `queryRunner` - 用于在数据库中插入员工对象的 `QueryRunner` 对象。

为了理解上述与 DBUtils 相关的概念，让我们编写一个运行插入查询的示例。为了编写我们的示例，让我们创建一个示例应用程序。

### 示例步骤

| 步 | 描述 |
| --- | --- |
| 1 | [更新在DBUtils - 第一个应用程序](/dbutils/dbutils_first_application.htm)一章下创建的文件`MainApp.java`。 |
| 2 | 如下所述编译并运行应用程序。 |

以下是`Employee.java`的内容。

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

以下是`MainApp.java`文件的内容。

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
         int insertedRecords = queryRunner.update(conn,
            "INSERT INTO employees(id,age,first,last) VALUES (?,?,?,?)",
            104,30, "Sohan","Kumar");
         System.out.println(insertedRecords + " record(s) inserted");
      } finally {
         DbUtils.close(conn);
      }
   }
}
```

创建完源文件后，让我们运行该应用程序。如果您的应用程序一切正常，它将打印以下消息 -

```
1 record(s) inserted.
```