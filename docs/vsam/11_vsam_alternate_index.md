# VSAM - 替代索引

* * *

备用索引是除了主索引之外为 KSDS/ESDS 数据集创建的附加索引。备用索引通过使用多个键来提供对记录的访问。备用索引的键可以是非唯一键，也可以有重复项。

## 创建替代索引

以下步骤用于创建备用索引 -

*   定义备用索引
*   定义路径
*   建筑索引

## 定义备用索引

备用索引是使用**DEFINE AIX**命令定义的。

```
DEFINE AIX                              -
(NAME(alternate-index-name)             -
RELATE(vsam-file-name)                  -
CISZ(number)                            -
FREESPACE(CI-Percentage,CA-Percentage)  -
KEYS(length offset)                     -
NONUNIQUEKEY / UNIQUEKEY                -
UPGRADE / NOUPGRADE                     -
RECORDSIZE(average maximum))            -
DATA                                    -
   (NAME(vsam-file-name.data))          -
INDEX                                   -
   (NAME(vsam-file-name.index))

```

上面的语法显示了定义备用索引时使用的参数。我们已经在定义集群模块中讨论了一些参数，并且一些新参数用于定义备用索引，我们将在这里讨论 -

| 先生编号 | 参数及说明 |
| 1 | **定义 AIX**Define AIX 命令用于定义备用索引并指定其组件的参数属性。 |
| 2 | **姓名**NAME 指定备用索引的名称。 |
| 3 | **涉及**RELATE 指定为其创建备用索引的 VSAM 集群的名称。 |
| 4 | **非唯一键 / 唯一键**UNIQUEKEY 指定备用索引是唯一的，NONUNIQUEKEY 指定可能存在重复项。 |
| 5 | **升级/不升级**UPGRADE 指定如果修改了基本簇，则应修改备用索引；NOUPGRADE 指定如果修改了基本簇，则应保留备用索引。 |

### 例子

以下是一个基本示例，展示如何在 JCL 中定义备用索引 -

```
//SAMPLE JOB(TESTJCL,XXXXXX),CLASS = A,MSGCLASS = C
//STEP1  EXEC PGM = IDCAMS
//SYSPRINT DD  SYSOUT = *
//SYSIN    DD  *
   DEFINE AIX (NAME(MY.VSAM.KSDSAIX)      -
   RELATE(MY.VSAM.KSDSFILE)               -
   CISZ(4096)                             -
   FREESPACE(20,20)                       -
   KEYS(20,7)                             -
   NONUNIQUEKEY                           -
   UPGRADE                                -
   RECORDSIZE(80,80))                     -
   DATA(NAME(MY.VSAM.KSDSAIX.DATA))       -
   INDEX(NAME(MY.VSAM.KSDSAIX.INDEX))
/*

```

如果您将在大型机服务器上执行上述 JCL。它应该以 MAXCC = 0 执行，并将创建 MY.VSAM.KSDSAIX 备用索引。

## 定义路径

定义路径用于将备用索引与基本集群相关联。在定义路径时，我们指定路径的名称以及与该路径相关的备用索引。

```
DEFINE PATH                        -
NAME(alternate-index-path-name)    -
PATHENTRY(alternate-index-name))

```

上面的语法有两个参数。NAME 用于指定备用索引路径名称，PATHENTRY 用于指定备用索引名称。

### 例子

以下是在 JCL 中定义路径的基本示例 -

```
//SAMPLE JOB(TESTJCL,XXXXXX),CLASS = A,MSGCLASS = C
//STEP1  EXEC PGM = IDCAMS
//SYSPRINT DD  SYSOUT = *
//SYSIN    DD  *
DEFINE PATH                          -
   NAME(MY.VSAM.KSDSAIX.PATH)    -
   PATHENTRY(MY.VSAM.KSDSAIX))
/*

```

如果您将在大型机服务器上执行上述 JCL。它应该以 MAXCC = 0 执行，并且它将在备用索引到基本集群之间创建路径。

## 建筑索引

BLDINDEX 命令用于构建备用索引。BLDINDEX 读取 VSAM 索引数据集（或基本簇）中的所有记录，并提取构建备用索引所需的数据。

```
BLDINDEX                           -
INDATASET(vsam-cluster-name)       -
OUTDATASET(alternate-index-name))

```

上面的语法有两个参数。INDATASET 用于指定 VSAM 集群名称，OUTDATASET 用于指定备用索引名称。

### 例子

以下是在 JCL 中构建索引的基本示例 -

```
//SAMPLE JOB(TESTJCL,XXXXXX),CLASS = A,MSGCLASS = C
//STEP1  EXEC PGM = IDCAMS
//SYSPRINT DD  SYSOUT = *
//SYSIN    DD  *
   BLDINDEX                           -
   INDATASET(MY.VSAM.KSDSFILE)        -
   OUTDATASET(MY.VSAM.KSDSAIX))
/*

```

如果您将在大型机服务器上执行上述 JCL。它应该以 MAXCC = 0 执行，并且它将构建索引。