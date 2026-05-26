# SAP BW on HANA - 高级 DSO

---

使用 HANA 优化对象，您可以实现更好的分析报告和数据分析性能。SAP BW 的 DSO 会自动优化以在 SAP HANA 数据库中激活。当您在 HANA 上迁移 SAP BW 时，所有标准 DSO 都会移动到列存储中的 SAP HANA 数据库。

要使用高级 DSO，您应该具有 SAP HANA 数据库支持包 08 或更高版本，并且在后端您应该具有 SAP BW 7.4 SPS9。

## 创建基于HANA数据库的高级DSO

转到 SAP HANA studio → BW 建模工具

要创建高级 DSO，请右键单击 InfoArea 并选择新建 `DataStoreObject`（高级）。

![创建高级 DSO](img/abb1f33a3e0823463e974bff2828ce3e.png)

提供以下详细信息并单击“完成”。

*   输入 DataStore 的名称 - 技术名称的长度可以在 3 到 9 个字符之间。如果您有 DataStore 对象的命名空间（高级），则名称只能是八个字符长。

*   数据存储描述

*   选择对象模板

![提供详细信息](img/d2ef150db4e292fba9b99f96d3f62b92.png)

您可以创建从标准 DSO 到在 HANA 数据库中创建的 Advanced DSO 的转换。转到 SAP BW 系统，展开 InfoCube 并将转换从现有 DSO 复制到新的 Advanced DSO。

![创造转型](img/346281bbcc2a975608da73e800542f39.png)

您可以创建新的转换并将数据加载到新的高级数据存储对象。