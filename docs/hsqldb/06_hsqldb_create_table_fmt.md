# HSQLDB - 创建表

创建表的基本强制要求是表名、字段名以及这些字段的数据类型。您还可以选择向表提供键约束。

## 句法

看看下面的语法。

```sql
CREATE TABLE table_name (column_name column_type);
```

## 例子

让我们创建一个名为`tutorials_tbl`的表，其中包含字段名称，例如`id`、`title`、`author`和`submission_date`。看看下面的查询。

```sql
CREATE TABLE tutorials_tbl (
   id INT NOT NULL,
   title VARCHAR(50) NOT NULL,
   author VARCHAR(20) NOT NULL,
   submission_date DATE,
   PRIMARY KEY (id) 
);
```

执行上述查询后，您将收到以下输出 -

```
(0) rows effected
```

## HSQLDB – JDBC 程序

以下是用于在 HSQLDB 数据库中创建名为`tutorials_tbl`的表的 JDBC 程序。将程序保存到`CreateTable.java`文件中。

```java
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.Statement;

public class CreateTable {

    public static void main(String[] args) {

        Connection con = null;
        Statement stmt = null;
        int result = 0;

        try {
            Class.forName("org.hsqldb.jdbc.JDBCDriver");
            con = DriverManager.getConnection("jdbc:hsqldb:hsql://localhost/testdb", "SA", "");
            stmt = con.createStatement();

            result = stmt.executeUpdate("CREATE TABLE tutorials_tbl (" +
                "id INT NOT NULL, title VARCHAR(50) NOT NULL," +
                "author VARCHAR(20) NOT NULL, submission_date DATE," +
                "PRIMARY KEY (id));");

        } catch (Exception e) {
            e.printStackTrace(System.out);
        }
        System.out.println("Table created successfully");
    }
}
```

您可以使用以下命令启动数据库。

```shell
>cd C:\hsqldb-2.3.4\hsqldb
hsqldb>java -classpath lib/hsqldb.jar org.hsqldb.server.Server --database.0 file:hsqldb/demodb --dbname.0 testdb
```

使用以下命令编译并执行上述程序。

```shell
>javac CreateTable.java
>java CreateTable
```

执行上述命令后，您将收到以下输出 -

```
Table created successfully
```