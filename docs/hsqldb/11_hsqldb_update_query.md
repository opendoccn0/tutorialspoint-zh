# HSQLDB - 更新查询

* * *

每当您想要修改表的值时，都可以使用 UPDATE 命令。这将修改任何 HSQLDB 表中的任何字段值。

## 句法

这是 UPDATE 命令的通用语法。

```
UPDATE table_name SET field1 = new-value1, field2 = new-value2 [WHERE Clause]

```

*   您可以更新一个或多个字段。
*   您可以使用 WHERE 子句指定任何条件。
*   您一次可以更新单个表中的值。

## 例子

让我们考虑一个示例，将教程的标题从“学习 C”更新为 ID 为“101”的“C 和数据结构”。以下是更新查询。

```
UPDATE tutorials_tbl SET title = 'C and Data Structures' WHERE id = 101;

```

执行上述查询后，您将收到以下输出。

```
(1) Rows effected

```

## HSQLDB – JDBC 程序

以下是 JDBC 程序，它将把教程标题从**Learn C**更新为id 为**101的****C 和数据结构**。将以下程序保存到**UpdateQuery.java**文件中。

 ****```
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.Statement;

public class UpdateQuery {

   public static void main(String[] args) {
      Connection con = null;
      Statement stmt = null;
      int result = 0;

      try {
         Class.forName("org.hsqldb.jdbc.JDBCDriver");
         con = DriverManager.getConnection(
            "jdbc:hsqldb:hsql://localhost/testdb", "SA", "");
         stmt = con.createStatement();
         result = stmt.executeUpdate(
            "UPDATE tutorials_tbl SET title = 'C and Data Structures' WHERE id = 101");
      } catch (Exception e) {
         e.printStackTrace(System.out);
      }
      System.out.println(result+" Rows effected");
   }
}

```

您可以使用以下命令启动数据库。

```
\>cd C:\hsqldb-2.3.4\hsqldb
hsqldb>java -classpath lib/hsqldb.jar org.hsqldb.server.Server --database.0
file:hsqldb/demodb --dbname.0 testdb

```

使用以下命令编译并执行上述程序。

```
\>javac UpdateQuery.java
\>java UpdateQuery

```

执行上述命令后，您将收到以下输出 -

```
1 Rows effected

```****