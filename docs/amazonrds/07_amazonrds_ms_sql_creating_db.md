# Amazon RDS - MS SQL 创建数据库

* * *

作为云平台，AWS 为您提供了在 RDS 中设置数据库的最少步骤。创建 MSSQL 数据库可以通过三种方式完成。使用 AWS 管理控制台、AWS CLI 或 AWS API。我们将一一研究这些方法。

# 使用AWS管理控制台

AWS 管理控制台是开始使用 RDS 的最便捷方式。您使用 AWS 账户详细信息登录 AWS 控制台，找到 RDS 服务，然后按照下面所示的步骤创建 MSm SQL 数据库实例。

## 步骤1

从控制台中选择 MySQL 数据库引擎。

![创建_mssql_step_1.JPG](img/dd7d2ac54077db8ae13275cd4cee76e9.png)

## 第2步

指定所需的数据库详细信息。

![指定_db_details_step_2.jpg](img/363c28988dce644757b4b6185413da08.png)

## 步骤3

在此步骤中，您决定数据库实例类、分配的存储量，还设置主密码以及其他一些详细信息。

![db_settings_step_3.jpg](img/a80124fd39ec57610e65c7c645b42b26.png)

## 阶梯—4

当您提到 vpc 和安全设置、加密、备份选项和日志导出等时，这是最后一步。为简洁起见，屏幕截图已缩短，仅显示重要选项。

![mssql_creation_complete.JPG](img/1252c5cfb3dbee61e19ed38525e950f1.png)

# 使用 CLI

要使用 AWS CLI 创建 MSSQL 数据库实例，请使用以下参数调用 create-db-instance 命令。

```
aws rds create-db-instance 
    --engine sqlserver-se \
    --db-instance-identifier mymsftsqlserver \
    --allocated-storage 250 \
    --db-instance-class db.m1.large \
    --db-security-groups mydbsecuritygroup \
    --db-subnet-group mydbsubnetgroup \
    --master-user-name masterawsuser \
    --master-user-password masteruserpassword \
    --backup-retention-period 3

```

# 使用API

要使用 Amazon RDS API 创建 MSSQL 数据库实例，我们使用如下所示的参数调用 CreateDBInstance 操作。

```
https://rds.amazonaws.com/
    ?Action=CreateDBInstance
    &AllocatedStorage=250
    &BackupRetentionPeriod=3
    &DBInstanceClass=db.m1.large
    &DBInstanceIdentifier=mydbinstance
    &DBSecurityGroups.member.1=mysecuritygroup
    &DBSubnetGroup=mydbsubnetgroup
    &Engine=sqlserver-se
    &MasterUserPassword=masteruserpassword
    &MasterUsername=masterawsuser
    &SignatureMethod=HmacSHA256
    &SignatureVersion=4
    &Version=2014-10-31
    &X-Amz-Algorithm=AWS4-HMAC-SHA256
    &X-Amz-Credential=AKIADQK/20140305/us-west-1/rds/aws4_request
    &X-Amz-Date=20140305T185838Z
    &X-Amz-SignedHeaders=content-type;host;user-agent;x-amz-content-sha256;x-amz-date
    &X-Amz-Signature=d445654615b1522c5b2b37c13bsseb7575hdh45e209d4b3a064a3

```