# OBIEE – 多个逻辑表源

当您从 BMM 层的逻辑表中当前未使用的物理表中拖放一列时，包含此类列的物理表将添加为新的逻辑表源 (LTS)。

当在 BMM 层使用多个表作为源表时，称为多逻辑表源。当事实表使用不同的物理表作为源时，您可以将事实表作为多个逻辑表源。

## 例子

BMM 层使用多个 LTS 将 Snowflake 模式转换为星型模式。

假设您有两个维度 - `Dim_Emp` 和 `Dim_Dept` 以及物理层中的一个事实表 `FCT_Attendance`。

在这里，您的 `Dim_Emp` 被规范化为 `Dim_Dept` 以实现 Snowflake 模式。所以在你的物理图中，它会是这样的 -

```
Dim_Dept<------Dim_Emp <-------FCT_Attendance
```

当我们将这些表移动到 BMM 层时，我们将创建一个单一维度表 `Dim_Employee`，其中包含对应于 `Dim_Emp` 和 `Dim_Dept` 的 2 个逻辑源。在您的 BMM 图中 -

```
Dim_Employee <-----------FCT_Attendance
```

这是一种可以在 BMM 层中使用多个 LTS 概念的方法。

### 指定内容

当您使用多个物理表作为源时，您可以在 BMM 图中扩展表源。它显示了从 BMM 层中获取数据的所有多个 LTS。

要查看 BMM 层中的表映射，请展开 BMM 层中逻辑表下的源。它将打开逻辑表源映射对话框。您可以检查映射的所有表以在逻辑表中提供数据。

![指定内容](img/c3ebc6b58cb1fb57e5df804887a3f131.png)