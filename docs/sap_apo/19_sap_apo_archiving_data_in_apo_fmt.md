# SAP APO - 在 APO 中归档数据

在SAP APO系统中，还可以实现主数据和生产信息。执行数据归档是为了从数据库中删除不相关的数据。

SAP APO 系统中可以获取以下数据 -

*   互换性主数据
*   在 PP/DS 中存档

## 归档互换性主数据

您必须使用归档对象 `CA_INCMD` 来归档数据库中与组和位置相关的所有数据。当您使用此实现对象时，可以从下表中获取数据 -

| 先生编号 | 表及说明 |
| 1 | `/INCMD/ADDINFO` 附加信息文本表 |
| 2 | `/INCMD/LKUP` 互换性查找表 |
| 3 | `/INCMD/LKUPLNK` 用于将位置链接到 IC 组的查找表 |
| 4 | `/INCMD/PNINCH` 头节点应用表 |
| 5 | `/INCMD/PNINCV` 视图节点的应用表 |
| 6 | `/INCMD/PRINC` 关系应用表 |
| 7 | `/INCMD/原理` 指定位置的数据表 |
| 8 | `/INCMD/PVINC` 变型应用表 |
| 9 | `PNODID` iPPE节点：识别 |
| 10 | `PNODTX` iPPE 节点：文本 |
| 11 | `POSVID` iPPE 变体：识别 |

## 在 PP/DS 中存档

在归档PP/DS中，仅实现生产跟踪信息实现ID `PPS_AHT`。它用于移动不再相关的数据，并将数据移动到存档文件。

当您使用此归档对象时，数据将从下表中归档 -

| 先生编号 | 表及说明 |
| 1 | `/SAPAPO/AHT_TRCO` 每个订单的生产跟踪信息，包括客户包括 |
| 2 | `/SAPAPO/AHT_TRCS` 生产跟踪信息：客户的附加数据包括客户包括 |
| 3 | `/SAPAPO/AHT_TRIF` 生产跟踪信息文件 |

```
if (condVar > someVal) {console.log("xxx")}
```