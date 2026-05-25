# Amazon RDS - MS SQL 连接到数据库

要连接到 Amazon RDS MSSQL 服务器，我们需要一个客户端软件。在本例中，我们使用 `Sql Server Management Studio`。使用链接 [`SSMS`](https://docs.microsoft.com/en-us/sql/ssms/download-sql-server-management-studio-ssms?view=sql-server-2017)安装它。

成功安装后，我们按照以下步骤将其连接到 `Amazon RDS`。

## 步骤1

从数据库实例详细信息获取端点。

![mssql_endpoint.jpg](img/9a1a85a272323e59b6282cedf61d6906.png)

## 第2步

使用端点和主用户凭据作为连接详细信息。

![mssql_conn_details.jpg](img/f53c3a3634e5e2b6720a860c2481023f.png)

## 步骤3

连接后，我们会看到以下窗口。

![mssql_connected.JPG](img/8d552288d94b9e3e99497755f0c3d4c1.png)

## 步骤4

我们还可以查询 `MSSQL DB`，如下所示。

![mssql_query.JPG](img/46404bdf7e283f620c5ea24d0d653bc8.png)