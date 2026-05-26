# SAP Simple Finance - 管理会计

---

在简单财务中，管理会计涉及控制和企业控制模块。财务会计处理总账科目主数据 - 科目表、公司代码；然而，管理会计包括成本控制范围下的成本要素。

下图显示了管理会计和财务会计之间的区别。

![会计](img/612387f6ba125287e53380bffda7cc0d.png)

## SAP Simple Finance 的技术变更

*   COEP 值类型的实际数据 - 04 和 11 存储在 `ACDOCA` 表中。
*   长时间运行订单所需的实际数据 `COSP_BAK`、`COSS_BAK` 存储在 `ACDOCA` 表中。
*   您拥有提供的兼容性视图 `V_<Tablename>` 来重现旧结构。
*   通过使用视图 `V_<Tablename>`，您仍然可以访问旧表中的数据。
*   除“04”和“11”之外的值类型仍存储在 `COEP`、`COSP_BAK`、`COSS_BAK` 中。

## 控制中的文档类型

通过使用 SAP Simple Finance，可以将控制流程过帐到分类帐组中，并且您还可以指定文档类型。

在 SAP Simple Finance 中，在用户界面上为 `KB11N`、`KB41N` 和 `KB15N` 启用。

![文件类型](img/ca88e842428bcdc165880554f35d00e5.png)