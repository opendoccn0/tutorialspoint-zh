# SAP HANA 管理员 - 与 Hadoop 集成

在 SAP HANA 系统中，您还可以将 SAP HANA 计算能力与 Hadoop 集成，以更快的速度处理海量数据。Hadoop 系统用于存储大量非结构化数据，HANA 提供高速数据分析。

以下场景可用于将 SAP HANA 系统连接到 Hadoop：
*   Hive ODBC 驱动程序
*   智能数据整合
*   HANA Spark 控制器

要在 HANA Studio 中使用 Smart Data Access 连接 Hadoop 系统，请选择适配器名称：Hadoop。在连接属性中，输入 URL 和凭据。

![连接属性](img/01797638538463b28d58aedb185102e7.png)

您还可以使用以下 SQL 语句创建远程连接来连接 Hadoop 系统。我们在这里选择身份验证类型作为密码：

```sql
CREATE REMOTE SOURCE RC_Hadoop 
ADAPTER "hadoop" 
CONFIGURATION 'webhdfs_url = http:// 
<full_qualified_domain_name> 
: 
50070;webhcat_url = http:// 
<full_qualified_domain_name> 
:50111' 
WITH CREDENTIAL TYPE 'PASSWORD' 
USING 'user = username;password = pwd';
```

在 HANA Studio SQL 编辑器中输入上述 SQL 语句，然后单击“执行”按钮。

![SQL编辑器](img/4fe0c84055e6e1d1e3c1a7c1ce111338.png)

这样，您就可以使用 HANA Studio 中的智能数据集成将 SAP HANA 系统与 Hadoop 集成。