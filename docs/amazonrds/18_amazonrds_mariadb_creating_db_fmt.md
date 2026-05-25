# Amazon RDS - MariaDB 创建数据库

作为云平台，AWS 为您提供了在 RDS 中设置数据库的最少步骤。创建 MariaDB 可以通过三种方式完成。使用 AWS 管理控制台、AWS CLI 或 AWS API。我们将一一研究这些方法。

## 使用 AWS 管理控制台

AWS 管理控制台是开始使用 RDS 的最便捷方式。您使用 AWS 账户详细信息登录 AWS 控制台，找到 RDS 服务，然后按照下面所示的步骤创建 MariaDB 实例。

### 步骤 1

从控制台中选择 MariaDB 引擎。

![mariadb_creation_step_1.JPG](img/dd1dfb9956b2b89f1eaf0df7ac427269.png)

### 步骤 2

指定所需的数据库详细信息。

![mariadb_step_2.JPG](img/929fc9fdab8f1b02685acc7c4e57873a.png)

### 步骤 3

在此步骤中，您决定数据库实例类、分配的存储量，还设置主密码以及其他一些详细信息。

![mariadb_step_3.JPG](img/4247dc238483e8f31b919042d5284101.png)

### 步骤 4

当您提到 `vpc` 和安全设置、加密、备份选项和日志导出等时，这是最后一步。为简洁起见，屏幕截图已缩短，仅显示最终选项。

![maria_db_step_4.JPG](img/7442bf9ed44d4c5dcef2fb53b1372b22.png)

### 步骤 5

在最后一步中，我们选择创建数据库选项。

![maria_db_step_5.JPG](img/8a6ffedfe8fa7ef0c586942ac4792683.png)

## 使用 CLI

要使用 AWS CLI 创建 MariaDB 实例，请使用以下参数调用 `create-db-instance` 命令。

```
aws rds create-db-instance \
    --db-instance-identifier mydbinstance \
    --db-instance-class db.m4.xlarge \
    --engine mariadb \
    --allocated-storage 20 \
    --master-username masteruser \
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
    &DBInstanceClass=db.m4.xlarge
    &DBInstanceIdentifier=mydbinstance
    &DBName=mydatabase
    &DBSecurityGroups.member.1=mysecuritygroup
    &DBSubnetGroup=mydbsubnetgroup
    &Engine=mariadb
    &MasterUserPassword=masteruserpassword
    &MasterUsername=masterawsuser
    &Version=2014-10-31
    &X-Amz-Algorithm=AWS4-HMAC-SHA256
    &X-Amz-Credential=AKIADQKE4SARGYLE/20140213/us-west-2/rds/aws4_request
    &X-Amz-Date=20140213T162136Z
    &X-Amz-SignedHeaders=content-type;host;user-agent;x-amz-content-sha256;x-amz-date
    &X-Amz-Signature=8052a76dfb18469393c5f0182cdab0ebc224a9c7c5c949155376c1c250fc7ec3
```