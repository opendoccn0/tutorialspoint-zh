# SAP HANA 管理员 - 关键命令

* * *

### 显示HANA数据库的一般信息，必须在命令行中执行

```
hdbsql -n localhost -i 1 -u username -p Password \s 

```

该命令将显示HANA数据库的详细信息，例如主机名、数据库、用户、内核版本、SQLDBC版本等。

### 查看HANA数据库并发数据库登录情况

```
hdbsql -n localhost -i 1 -u username -p Password 
"SELECT CNO,TITLE,FIRSTNAME,NAME,ZIP FROM Database_Name" 

```

上面的命令显示以下有关并发会话的结果 -

```
CNO | TITLE | FIRSTNAME | NAME | ZIP 

```

### 从 HDB 启动和停止 HANA 数据库

要使用 HDB 启动和停止 HANA 数据库，您必须以 <sid>adm 身份登录 HANA 系统主机并运行以下命令 -

```
/usr/sap/<SID>/HDB<instance number>/HDB start 
/usr/sap/<SID>/HDB<instance number>/HDB stop 

```