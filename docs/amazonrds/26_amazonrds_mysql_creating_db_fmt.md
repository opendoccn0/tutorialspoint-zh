# Amazon RDS - MySQL 创建数据库

作为云平台，AWS 为您提供了在 RDS 中设置数据库的最少步骤。创建 MYSqlDB 可以通过三种方式完成。使用 AWS 管理控制台、AWS CLI 或 AWS API。我们将一一研究这些方法。

## 使用 AWS 管理控制台

AWS 管理控制台是开始使用 RDS 的最便捷方式。您使用 AWS 账户详细信息登录 AWS 控制台，找到 RDS 服务，然后按照下面所示的步骤创建 MariaDB 实例。

### 步骤 1

从控制台中选择 MSSql 引擎。

![create_mysqldb_step_1.jpg](img/7cfe83a7b6b0f729c1e604a9fd36bd55.png)

### 步骤 2

指定所需的数据库详细信息。

![create_mysqldb_step_3.jpg](img/8b68cf13b816f80d49f2dd3c99b1a7f9.png)

### 步骤 3

在此步骤中，您决定数据库实例类、分配的存储量，还设置主密码以及其他一些详细信息。

![create_mysqldb_step_4.jpg](img/d587cb4dd1000e63a1ecd96df7177615.png)

### 步骤 4

最后一步是单击“创建数据库”，然后使用可用端点创建 MySql 数据库，如下所示。

![连接_mysql_1.jpg](img/d9cdeb4bdd0c911bdaade895cc264fcb.png)

## 使用 CLI

要使用 AWS CLI 创建 MySql 数据库实例，请使用以下参数调用 `create-db-instance` 命令。

```
aws rds create-db-instance \
    --db-instance-identifier mydbinstance \
    --db-instance-class db.m1.small \
    --engine MySQL \
    --allocated-storage 20 \
    --master-username masterawsuser \
    --master-user-password masteruserpassword \
    --backup-retention-period 3
```

## 使用 API

要使用 Amazon RDS API 创建 MariaDB 实例，我们使用如下所示的参数调用 `CreateDBInstance` 操作。

```
https://rds.us-west-2.amazonaws.com/
    ?Action=CreateDBInstance
    &AllocatedStorage=20
    &BackupRetentionPeriod=3
    &DBInstanceClass=db.m3.medium
    &DBInstanceIdentifier=mydbinstance
    &DBName=mydatabase
    &DBSecurityGroups.member.1=mysecuritygroup
    &DBSubnetGroup=mydbsubnetgroup
    &Engine=mysql
    &MasterUserPassword=masteruserpassword
    &MasterUsername=masterawsuser
    &Version=2014-10-31
    &X-Amz-Algorithm=AWS4-HMAC-SHA256
    &X-Amz-Credential=AKIADQKE4SARGYLE/20140213/us-west-2/rds/aws4_request
    &X-Amz-Date=20140213T162136Z
    &X-Amz-SignedHeaders=content-type;host;user-agent;x-amz-content-sha256;x-amz-date
    &X-Amz-Signature=8052a76dfb18469393c5f0182cdab0ebc224a9c7c5c949155376c1c250fc7ec3
```