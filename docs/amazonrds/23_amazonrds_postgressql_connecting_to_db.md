# Amazon RDS - PostgreSQL 连接到数据库

* * *

要连接到 Amazon RDS PostgreSQL 数据库，我们需要一个客户端软件。在本例中我们使用 pgAdmin。使用链接 [pgAdmin](https://www.pgadmin.org/download/)安装它。

成功安装后，我们按照以下步骤将其连接到 Amazon RDS。

## 步骤1

从数据库实例详细信息获取端点。

![pgadmin_db_details.JPG](img/a6a9e3e52c87ac56bd8cd183e422d1bb.png)

## 第2步

由于它是基于浏览器的界面，因此选择添加服务器选项，如下图所示。

![pgadmin_1.JPG](img/947bbd9c3d1a19700bb9e31f4e33c6a8.png)

## 步骤3

使用端点和主用户凭据作为连接详细信息。

![pgadmin_2.JPG](img/39695e80c8cac7c7185e1c718e861f11.png)

## 步骤4

连接后，我们会看到以下窗口。

![pgadmin_3.JPG](img/832a6ad72407634b2975d54caacfbf64.png)