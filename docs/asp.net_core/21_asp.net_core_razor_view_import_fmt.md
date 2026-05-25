# ASP.NET Core - Razor 视图导入

在本章中，我们将讨论 Razor 视图导入。除了 `ViewStart` 文件之外，还有一个 `ViewImports` 文件，MVC 框架在渲染任何视图时都会查找该文件。

与 `ViewStart` 文件一样，我们可以将 `ViewImports.cshtml` 放入文件夹中，`ViewImports` 文件可以影响文件夹层次结构中的所有视图。

![查看进口](img/4528bb25a72112866ae6bc646181ad52.png)

- 此视图对于此版本的 MVC 来说是新的，在以前的 MVC 版本中，我们可以使用 XML 配置文件来配置 Razor 视图引擎的某些方面。
- 这些 XML 文件现在已经消失，我们使用代码代替。
- `ViewImports` 文件是我们可以编写代码并放置常用指令以提取视图所需的命名空间的地方。
- 如果视图中有我们常用的命名空间，我们可以让 `using` 指令在 `ViewImports` 文件中出现一次，而不是在每个视图中都使用 `using` 指令或键入类的完整命名空间。

## 例子

让我们举一个简单的例子来看看如何将 `using` 指令移动到 `ViewImports` 中。在 `Index` 视图中，我们有一个 `using` 指令来引入名称空间 `FirstAppDemo.Controllers`，如以下程序所示。

```
@using FirstAppDemo.Controllers 
@model HomePageViewModel  
@{  
   ViewBag.Title = "Home"; 
} 
<h1>Welcome!</h1>

<table> 
   @foreach (var employee in Model.Employees) { 
      <tr> 
         <td> 
            @Html.ActionLink(employee.Id.ToString(), "Details", new { id = employee.Id })
         </td> 
         <td>@employee.Name</td> 
      </tr> 
   } 
</table>
```

`using` 指令将允许从 Razor 视图生成的代码正确编译。如果不使用 `using` 指令，C# 编译器将无法找到此 `Employee` 类型。要查看员工类型，让我们从 `Index.cshtml` 文件中删除 `using` 指令。

```
@model HomePageViewModel 
@{  
    ViewBag.Title = "Home"; 
} 
<h1>Welcome!</h1>

<table> 
   @foreach (var employee in Model.Employees) { 
      <tr>
         <td>
            @Html.ActionLink(employee.Id.ToString(), "Details", new { id = employee.Id })
         </td> 
         <td>@employee.Name</td> 
      </tr> 
   } 
</table>
```

现在，运行该应用程序。

![索引 CSHtml](img/25c3d26fc2ff127ddac16da9fcaa4d4a.png)

您将看到错误之一，指出找不到类型或命名空间 `HomePageViewModel`。这可能是因为您的多个视图需要相同的 `using` 指令。因此，我们不要将其放置在每个视图中，而是在 `Views` 文件夹中创建一个视图导入。只需右键单击“视图”文件夹并选择“添加”→“新项目”，即可将 `using` 语句添加到每个视图。

![主页模型视图](img/1beae95061c17f7176de04aca1ea5091.png)

在中间窗格中，选择 MVC 视图导入页面。默认情况下，名称为 `_ViewImports.cshtml`。就像 `ViewStart` 一样，我们不能使用此文件来渲染 HTML，因此让我们单击“添加”按钮。

![查看导入的 Cshtml](img/a75d544f12c9186db38b2f66982b5e35.png)

现在将其中的 `using` 指令添加到 `_ViewImports.cshtml` 文件中，如下所示。

```
@using FirstAppDemo.Controllers
```

现在，此文件夹或任何子文件夹中出现的所有视图都将能够使用 `FirstAppDemo.Controllers` 中的类型，而无需指定确切的 `using` 语句。让我们再次运行您的应用程序，您可以看到视图现在正在工作。

![FirstAppDemo 控制器](img/473c2d018a8b8ec6a20cadab1ea26090.png)