# 创建计算度量

---

您还可以在基于 OLAP 数据源构建的 OLAP Universe 中创建计算度量。以下 OLAP 数据源仅支持计算度量 -
*   SAP 业务仓库 (BW)
*   MSAS 2000 和 2005

计算度量的语法如下所示 -
```
<EXPRESSION></EXPRESSION>
```

## 在 UDT 中使用函数

在 UDT 中，您可以使用以下函数在计算度量的表达式中 -
*   `@迅速的`
*   `@选择`
*   `@多变的`
*   `@在哪里`

## 创建 OLAP Universe 的步骤

要创建 OLAP Universe，请使用以下步骤 -

1.  在 UDT 中，打开 OLAP Universe 并在 Universe 中插入新的度量对象。
    ![联机分析处理宇宙](img/3fc991161533f18011b615998c3499e8.png)
2.  接下来是将对象定义作为 XML/MDX 表达式传递到 Where 条件中。
3.  单击“解析”以查看对象定义并修复任何错误，然后单击“确定”以保存对象定义。
4.  要执行完整性检查，请导航至“工具”→ `检查完整性`。完整性检查验证 XML 语法和任何 Universe 设计工具 `@FUNCTIONS`。
    ![功能](img/b71a76b88da17b0aeb2fa1d38cc5ceac.png)