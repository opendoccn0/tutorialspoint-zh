# HSQLDB - 选择查询

* * *

SELECT命令用于从HSQLDB数据库中获取记录数据。在这里，您需要在 Select 语句中提及必填字段列表。

## 句法

以下是选择查询的通用语法。

```
SELECT field1, field2,...fieldN table_name1, table_name2...
[WHERE Clause]
[OFFSET M ][LIMIT N]

```

*   您可以在单个 SELECT 命令中获取一个或多个字段。

*   您可以指定星号 (*) 来代替字段。在这种情况下，SELECT 将返回所有字段。

*   您可以使用 WHERE 子句指定任何条件。

*   您可以使用 OFFSET 指定一个偏移量，从该偏移量 SELECT 将开始返回记录。默认情况下，偏移量为零。

*   您可以使用 LIMIT 属性限制退货数量。

## 例子

**下面是一个从tutorials_tbl**表中获取所有记录的id、title 和author 字段的示例。我们可以通过使用 SELECT 语句来实现这一点。以下是示例的查询。

```
SELECT id, title, author FROM tutorials_tbl

```

执行上述查询后，您将收到以下输出。

```
+------+----------------+-----------------+
|  id  |      title     |    author       |
+------+----------------+-----------------+
| 100  |     Learn PHP  |    John Poul    |
| 101  |     Learn C    |    Yaswanth     |
| 102  |   Learn MySQL  |     Abdul S     |
| 103  |   Learn Excell |   Bavya kanna   |
| 104  |   Learn JDB    |    Ajith kumar  |
| 105  |   Learn Junit  |   Sathya Murthi |
+------+----------------+-----------------+

```

## HSQLDB – JDBC 程序

下面是 JDBC 程序，它将从**tutorials_tbl**表中获取所有记录的id、title 和author 字段。将以下代码保存到**SelectQuery.java**文件中。

```
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.ResultSet;
import java.sql.Statement;

public class SelectQuery {

   public static void main(String[] args) {
      Connection con = null;
      Statement stmt = null;
      ResultSet result = null;

      try {
         Class.forName("org.hsqldb.jdbc.JDBCDriver");
         con = DriverManager.getConnection(
            "jdbc:hsqldb:hsql://localhost/testdb", "SA", "");
         stmt = con.createStatement();
         result = stmt.executeQuery(
            "SELECT id, title, author FROM tutorials_tbl");

         while(result.next()){
            System.out.println(result.getInt("id")+" | "+
               result.getString("title")+" | "+
               result.getString("author"));
         }
      } catch (Exception e) {
         e.printStackTrace(System.out);
      }
   }
}

```

您可以使用以下命令启动数据库。

```
\>cd C:\hsqldb-2.3.4\hsqldb
hsqldb>java -classpath lib/hsqldb.jar org.hsqldb.server.Server --database.0
file:hsqldb/demodb --dbname.0 testdb

```

使用以下命令编译并执行上述代码。

```
\>javac SelectQuery.java
\>java SelectQuery

```

执行上述命令后，您将收到以下输出 -

```
100 | Learn PHP | John Poul
101 | Learn C | Yaswanth
102 | Learn MySQL | Abdul S
103 | Learn Excell | Bavya Kanna
104 | Learn JDB | Ajith kumar
105 | Learn Junit | Sathya Murthi

```