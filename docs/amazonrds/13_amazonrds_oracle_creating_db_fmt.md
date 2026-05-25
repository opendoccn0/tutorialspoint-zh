# Amazon RDS - Oracle 创建数据库

作为云平台，AWS为您提供了在RDS中设置数据库的最少步骤。创建Oracle DB可以通过三种方式完成：使用AWS管理控制台、AWS CLI或AWS API。我们将一一研究这些方法。

## 使用AWS管理控制台

AWS管理控制台是开始使用RDS的最便捷方式。您使用AWS账户详细信息登录AWS控制台，找到RDS服务，然后按照下面所示的步骤创建Oracle SQL数据库实例。

### 步骤1
从控制台中选择Oracle数据库引擎。

![oracle_create_db_1.jpg](img/938f8c7539671c70dc1d39a88735ecab.png)

### 步骤2
指定所需的数据库详细信息。

![oracle_create_db_2.jpg](img/848852a2a056032807825309b241afee.png)

### 步骤3
在此步骤中，您决定数据库实例类、分配的存储量，还设置主密码以及其他一些详细信息。

![oracle_create_db_3.jpg](img/6b0a40ceebc41aa3d92a35a699f6c0e7.png)

### 步骤4
当您提到`vpc`和安全设置、加密、备份选项和日志导出等时，这是最后一步。为简洁起见，屏幕截图已缩短，仅显示重要选项。

![oracle_create_db_4.jpg](img/ca39cee28a856bf3b04f0e857911a6f7.png)

## 使用CLI

要使用AWS CLI创建Oracle数据库实例，请使用以下参数调用`create-db-instance`命令。

```
aws rds create-db-instance \
    --engine oracle-se1 \
    --db-instance-identifier mydbinstance \
    --allocated-storage 20 \ 
    --db-instance-class db.m1.small \
    --db-security-groups mydbsecuritygroup \
    --db-subnet-group mydbsubnetgroup \
    --master-username masterawsuser \
    --master-user-password masteruserpassword \
    --backup-retention-period 3
```

## 使用API

要使用Amazon RDS API创建Oracle数据库实例，我们使用如下所示的参数调用`CreateDBInstance`操作。

```
https://rds.amazonaws.com/
    ?Action=CreateDBInstance
    &AllocatedStorage=250
    &BackupRetentionPeriod=3
    &DBInstanceClass=db.m1.large
    &DBInstanceIdentifier=mydbinstance
    &DBSecurityGroups.member.1=mysecuritygroup
    &DBSubnetGroup=mydbsubnetgroup
    &Engine=oracle-se1
    &MasterUserPassword=masteruserpassword
    &MasterUsername=masterawsuser
    &SignatureMethod=HmacSHA256
    &SignatureVersion=4
    &Version=2014-10-31
    &X-Amz-Algorithm=AWS4-HMAC-SHA256
    &X-Amz-Credential=AKIADQKE4SARGYLE/20140305/us-west-1/rds/aws4_request
    &X-Amz-Date=20140305T185838Z
    &X-Amz-SignedHeaders=content-type;host;user-agent;x-amz-content-sha256;x-amz-date
    &X-Amz-Signature=b441901545441d3c7a48f63b5b1522c5b2b37c137500c93c45e209d4b3a064a3
```