# 实体框架 - 迁移

在 Entity Framework 5 和以前版本的 Entity Framework 中，代码在作为 .NET Framework 的一部分提供的核心库（主要是 `System.Data.Entity.dll`）之间划分，而附加库（主要是 `EntityFramework.dll`）则被分发和发布使用 NuGet 进行交付，如下图所示。

![点网框架](img/4a4937b8cdb0352b8b726203a0592a23.png)

在 Entity Framework 6 中，以前属于 .NET 框架一部分的核心 API 也作为 NuGet 包的一部分提供和分发。

![核心API](img/a9e6b458f9755d8ff01740d9ad84a238.png)

这是允许实体框架开源所必需的。但是，因此，每当需要将应用程序从旧版本的实体框架迁移或升级到 EF 6 时，都需要重新构建应用程序。

如果您的应用程序使用 EF 4.1 及更高版本中附带的 `DbContext`，则迁移过程非常简单。但如果您的应用程序是 `ObjectContext`，那么几乎不需要做更多的工作。

让我们看一下将现有应用程序升级到 EF6 需要执行的以下步骤。

### `步骤 1`
第一步是以 .NET Framework 4.5.2 为目标，然后右键单击您的项目并选择属性。

![升级EF6](img/4c15a8898a6ab240ae0eefeea143dbbe.png)

### `步骤 2`
再次右键单击您的项目并选择管理 NuGet 包...

![管理 NuGet 包](img/d54037a9cd030ff09963aa2cb83e4dfa.png)

### `步骤 3`
在 Online 选项卡下选择 EntityFramework 并单击 Install。确保删除对 `System.Data.Entity.dll` 的程序集引用。

当您安装 EF6 NuGet 包时，它应该自动从您的项目中删除对 `System.Data.Entity` 的任何引用。

### `步骤 4`
如果您有任何使用 EF 设计器创建的模型，那么您还需要更新代码生成模板以生成 EF6 兼容代码。

### `步骤 5`
在解决方案资源管理器中的 edmx 文件下，删除通常命名为 `<edmx_file_name>.tt` 和 `<edmx_file_name>.Context.tt` 的现有代码生成模板。

![埃德米克斯](img/ec46f9bd9c933a0fd69a2bdd1ee7afdf.png)

### `步骤 6`
在 EF 设计器中打开模型，右键单击设计图面并选择添加代码生成项...

### `步骤 7`
添加适当的 EF 6.x 代码生成模板。

![代码生成模板](img/3391700688fe0cfbfc24a7fd34968f21.png)

它还会自动生成 EF6 兼容代码。

如果您的应用程序使用 EF 4.1 或更高版本，则无需更改代码中的任何内容，因为 `DbContext` 和 Code First 类型的命名空间没有更改。

但是，如果您的应用程序使用旧版本的实体框架，则以前位于 `System.Data.Entity.dll` 中的 `ObjectContext` 等类型已移至新的命名空间。

### `步骤 8`
您将需要更新您的 using 或 Import 指令以针对 EF6 进行构建。

命名空间更改的一般规则是 `System.Data.*` 中的任何类型都会移动到 `System.Data.Entity.Core.*`。以下是其中一些 -

*   `System.Data.EntityException` ⇒ `System.Data.Entity.Core.EntityException`
*   `System.Data.Objects.ObjectContext` ⇒ `System.Data.Entity.Core.Objects.ObjectContext`
*   `System.Data.Objects.DataClasses.RelationshipManager` ⇒ `System.Data.Entity.Core.Objects.DataClasses.RelationshipManager`

某些类型位于 `Core` 命名空间中，因为它们不直接用于大多数基于 `DbContext` 的应用程序。

*   `System.Data.EntityState` ⇒ `System.Data.Entity.EntityState`
*   `System.Data.Objects.DataClasses.EdmFunctionAttribute` ⇒ `System.Data.Entity.DbFunctionAttribute`

您现有的实体框架项目将在实体框架 6.0 中运行，无需任何重大更改。