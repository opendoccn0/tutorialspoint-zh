# Amazon RDS - PostgresSQL 创建数据库

作为云平台，AWS 为您提供了在 RDS 中设置数据库的最少步骤。创建 PostgreSQL 可以通过三种方式完成。使用 AWS 管理控制台、AWS CLI 或 AWS API。我们将一一研究这些方法。

## 使用 AWS 管理控制台

AWS 管理控制台是开始使用 RDS 的最便捷方式。您使用 AWS 账户详细信息登录 AWS 控制台，找到 RDS 服务，然后按照下面所示的步骤创建 PostgreSQL 实例。

### 步骤 1

从控制台中选择 PostgreSQL 引擎。

![create_postgresSQL_step_1.JPG](img/09d9784dc273fb9e50aa33c0c4cc9ac3.png)

### 步骤 2

指定所需的数据库详细信息。

![mariadb_step_2.JPG](img/929fc9fdab8f1b02685acc7c4e57873a.png)

### 步骤 3

在此步骤中，您决定数据库实例类、分配的存储量，还设置主密码以及其他一些详细信息。

![create_postgresSQL_step_3.JPG](img/a7896a2ec5f239060d031b938bf33be0.png)

### 步骤 4

当您提到 vpc 和安全设置、加密、备份选项和日志导出等时，这是最后一步。为简洁起见，屏幕截图已缩短，仅显示最终选项。

![create_postgresSQL_step_4.JPG](img/2f86f661818cad12d43a049b4a44daed.png)

### 步骤 5

在最后一步中，我们选择创建数据库选项。

![create_postgresSQL_step_5.JPG](img/a09ea8c8fdececeaa4bc78281f822bc6.png)

## 使用 CLI

要使用 AWS CLI 创建 PostgreSQL 数据库实例，请使用以下参数调用 `create-db-instance` 命令。

```
aws rds create-db-instance 
    --db-instance-identifier pgdbinstance \
    --allocated-storage 20 \ 
    --db-instance-class db.t2.small \
    --engine postgres \
    --master-username masterawsuser \
    --master-user-password masteruserpassword
```

## 使用 API

要使用 Amazon RDS API 创建 PostgreSQL 实例，我们使用如下所示的参数调用 `CreateDBInstance` 操作。

```
https://rds.amazonaws.com/
    ?Action=CreateDBInstance
    &AllocatedStorage=20
    &BackupRetentionPeriod=3
    &DBInstanceClass=db.t2.small
    &DBInstanceIdentifier=pgdbinstance
    &DBName=mydatabase
    &DBSecurityGroups.member.1=mysecuritygroup
    &DBSubnetGroup=mydbsubnetgroup
    &Engine=postgres
    &MasterUserPassword= &MasterUsername= <masterawsuser>&SignatureMethod=HmacSHA256
    &SignatureVersion=4
    &Version=2013-09-09
    &X-Amz-Algorithm=AWS4-HMAC-SHA256
    &X-Amz-Credential=AKIADQKE4SARGYLE/20140212/us-west-2/rds/aws4_request
    &X-Amz-Date=20140212T190137Z
    &X-Amz-SignedHeaders=content-type;host;user-agent;x-amz-content-sha256;x-amz-date
    &X-Amz-Signature=60d520ca0576c191b9eac8dbfe5617ebb6a6a9f3994d96437a102c0c2c80f88d</masterawsuser>
```