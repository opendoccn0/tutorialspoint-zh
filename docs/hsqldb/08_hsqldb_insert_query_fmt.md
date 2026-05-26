# HSQLDB - 插入查询

您可以使用`INSERT INTO`命令在HSQLDB中实现插入查询语句。您必须按照表中的列字段顺序提供用户定义的数据。

## 句法

以下是`INSERT`查询的通用语法。

```
INSERT INTO table_name (field1, field2,...fieldN)
VALUES (value1, value2,...valueN );
```

要将字符串类型数据插入表中，您必须使用双引号或单引号将字符串值提供到插入查询语句中。

## 例子

让我们考虑一个示例，该示例将一条记录插入到名为`tutorials_tbl`的表中，其值`id = 100`、`title = Learn PHP`、`Author = John Poul`，并且提交日期为当前日期。

以下是给定示例的查询。

```
INSERT INTO tutorials_tbl VALUES (100,'Learn PHP', 'John Poul', NOW());
```

执行上述查询后，您将收到以下输出 -

```
1 row effected
```

## HSQLDB – JDBC 程序

以下是JDBC程序，用于将记录插入具有给定值的表中，`id = 100`，`title = Learn PHP`，`Author = John Poul`，提交日期为当前日期。看看给定的程序。将代码保存到`InserQuery.java`文件中。

```
import java.sql.Connection; 
import java.sql.DriverManager; 
import java.sql.Statement;

public class InsertQuery {
   public static void main(String[] args) { 
      Connection con = null; 
      Statement stmt = null; 
      int result = 0; 
      try { 
         Class.forName("org.hsqldb.jdbc.JDBCDriver"); 
         con = DriverManager.getConnection( "jdbc:hsqldb:hsql://localhost/testdb", "SA", ""); 
         stmt = con.createStatement(); 
         result = stmt.executeUpdate("INSERT INTO tutorials_tbl 
            VALUES (100,'Learn PHP', 'John Poul', NOW())"); 
         con.commit(); 
      }catch (Exception e) { 
         e.printStackTrace(System.out); 
      } 
      System.out.println(result+" rows effected"); 
      System.out.println("Rows inserted successfully"); 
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
\>javac InsertQuery.java 
\>java InsertQuery
```

执行上述命令后，您将收到以下输出 -

```
1 rows effected 
Rows inserted successfully
```

尝试使用`INSERT INTO`命令将以下记录插入到`tutorials_tbl`表中。

| ID | 标题 | 作者 | 提交日期 |
| --- | --- | --- | --- |
| 101 | 学习C语言 | 亚斯旺斯 | 现在（） |
| 102 | 学习MySQL | 阿卜杜勒·S | 现在（） |
| 103 | 学习卓越 | 巴维亚卡纳 | 现在（） |
| 104 | 学习JDB | 阿Guice·库马尔 | 现在（） |
| 105 | 学习Junit | 沙迪亚穆蒂 | 现在（） |