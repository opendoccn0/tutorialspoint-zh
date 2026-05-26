# SAP 简单物流 - MIGO

在 SAP ERP Business Suite 中，您有 MB 事务，用于维护和显示系统中的货物移动。这些 MB 交易被称为`MIGO`的单屏通用交易所取代。

关于 MB 交易应注意以下几点 -

*   这些 MB 事务 - `MB01`、`MB02`、`MB03`、`MB04`、`MB05`、`MBOA`、`MB11`、`MB1A`、`MB1B`、`MB1C`、`MB31`。`MBNL`、`MBRL`、`MBSF`、`MBSL`、`MBST` 和 `MBSU` 已删除。

*   事务 - `MMBE_OLD` 已被事务 `MMBE` 取代。

*   您还可以使用名为 Stock Overflow 的 Fiori 应用程序。

*   上述 MB 交易不能用于客户编码。

*   这些交易代码仍然存在于系统中。但是，当从 SAP Easy access 调用它们时，会导致错误消息。

*   这些交易将很快停止。因此，使用这些事务的客户代码应使用功能模块 `BAPI_GOODSMVT_CREATE` 替换。

## 交易消除/死代码

在 SAP S/4 HANA 中，很少有事务（例如：`ME21`）尚未删除，并且很少有其他事务正在重定向到新事务，`VK01` 指向 `BP`，`MB03` 正在重定向到 `MIGO` 或抛出这些事务正在发生的错误消息不再可用。

**注意** - 这些事务的代码库仍然存在于系统中，并且尚未被消除，因此我的系统中可能存在死代码。

![死代码](img/e15f3d2c366f16afcdd153099203c775.png)

您可以从下拉列表中的不同选项中进行选择。

![取消材料](img/d309eb6ec4b5a7bc6f94f0d1acd61298.png)