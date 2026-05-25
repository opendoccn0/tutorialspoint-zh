# ASP.NET MVC - 数据模型

***

在本章中，我们将讨论如何在 ASP.NET MVC 框架应用程序中构建模型。模型存储根据来自控制器的命令检索并显示在视图中的数据。

模型是类的集合，您将在其中处理数据和业务逻辑。因此，基本上模型是特定于业务领域的容器。它用于与数据库交互。它还可用于操作数据以实现业务逻辑。

让我们通过创建一个新的 ASP.Net MVC 项目来看看 Model 的简单示例。

## 创建 ASP.NET MVC 项目

**步骤 1** - 打开 Visual Studio。单击文件 → 新建 → 项目菜单选项。将打开一个新的项目对话框。

![打开视觉工作室](img/ea557a9f29fe99fe835f8556e324595a.png)

**步骤 2** - 从左侧窗格中，选择模板 → Visual C# → Web。

**步骤 3** - 在中间窗格中，选择 ASP.NET Web 应用程序。

**步骤 4** - 在“名称”字段中输入项目名称“MVCSimpleApp”，然后单击“确定”继续。您将看到以下对话框，要求您设置 ASP.NET 项目的初始内容。

![MVC简单应用程序](img/0c74c783b6dd805f64ea231d2fd01955.png)

**步骤 5** - 为了简单起见，选择“空”选项并选中“添加文件夹和核心引用”部分中的 MVC 复选框，然后单击“确定”。它将创建一个具有最少预定义内容的基本 MVC 项目。

## 添加控制器

我们现在需要添加一个控制器。

**步骤 6** - 右键单击解决方案资源管理器中的控制器文件夹，然后选择添加 → 控制器。它将显示“添加支架”对话框。

![右键单击控制器文件夹](img/f02f05c256ff36f689091ec7352b2644.png)

**步骤 7** - 选择 MVC 5 控制器 - 带读/写操作选项。该模板将为控制器创建一个具有默认操作的 Index 方法。这还将列出其他方法，例如编辑/删除/创建。

**步骤 8** - 单击“添加”按钮，将出现“添加控制器”对话框。

![添加员工控制器](img/c8f3f73cbd76f3f9c118457558c6ebda.png)

**步骤 9** - 将名称设置为 `EmployeeController` 并单击“添加”按钮。

**步骤 10** - 您将在 Controllers 文件夹中看到一个新的 C# 文件 `EmployeeController.cs`，该文件已打开，可在 Visual Studio 中使用一些默认操作进行编辑。

```csharp
using System;
using System.Collections.Generic;
using System.Linq;
using System.Web;
using System.Web.Mvc;

namespace MVCSimpleApp.Controllers {
   public class EmployeeController : Controller{
      // GET: Employee
      public ActionResult Index(){
         return View();
      }

      // GET: Employee/Details/5
      public ActionResult Details(int id){
         return View();
      }

      // GET: Employee/Create
      public ActionResult Create(){
         return View();
      }

      // POST: Employee/Create
      [HttpPost]
      public ActionResult Create(FormCollection collection){
         try{
            // TODO: Add insert logic here
            return RedirectToAction("Index");
         }catch{
            return View();
         }
      }

      // GET: Employee/Edit/5
      public ActionResult Edit(int id){
         return View();
      }

      // POST: Employee/Edit/5
      [HttpPost]
      public ActionResult Edit(int id, FormCollection collection){
         try{
            // TODO: Add update logic here
            return RedirectToAction("Index");
         }catch{
            return View();
         }
      }

      // GET: Employee/Delete/5
      public ActionResult Delete(int id){
         return View();
      }

      // POST: Employee/Delete/5
      [HttpPost]
      public ActionResult Delete(int id, FormCollection collection){
         try{
            // TODO: Add delete logic here
            return RedirectToAction("Index");
         }catch{
            return View();
         }
      }
   }
}
```

## 添加模型

让我们添加一个模型。

**步骤 11** - 右键单击解决方案资源管理器中的模型文件夹，然后选择添加 → 类。

![右键单击模型文件夹](img/23932136b1fee8c02ed38543848fe775.png)

您将看到“添加新项目”对话框。

![添加新项目对话框](img/fb9a8b4d9b40d2401df757676127b943.png)

**步骤 12** - 在中间面板中选择 Class，然后在名称字段中输入 `Employee.cs`。

**步骤 13** - 使用以下代码向 `Employee` 类添加一些属性。

```csharp
using System;
using System.Collections.Generic;
using System.Linq;
using System.Web;

namespace MVCSimpleApp.Models {
   public class Employee{
      public int ID { get; set; }
      public string Name { get; set; }
      public DateTime JoiningDate { get; set; }
      public int Age { get; set; }
   }
}
```

## 更新控制器

让我们通过添加一个方法来更新 `EmployeeController.cs` 文件，该方法将返回员工列表。

```csharp
[NonAction]
public List<Employee> GetEmployeeList(){
   return new List<Employee>{
      new Employee{
         ID = 1,
         Name = "Allan",
         JoiningDate = DateTime.Parse(DateTime.Today.ToString()),
         Age = 23
      },
      new Employee{
         ID = 2,
         Name = "Carson",
         JoiningDate = DateTime.Parse(DateTime.Today.ToString()),
         Age = 45
      },
      new Employee{
         ID = 3,
         Name = "Carson",
         JoiningDate = DateTime.Parse(DateTime.Today.ToString()),
         Age = 37
      },
      new Employee{
         ID = 4,
         Name = "Laura",
         JoiningDate = DateTime.Parse(DateTime.Today.ToString()),
         Age = 26
      },
   };
}
```

**步骤 14** - 更新索引操作方法，如以下代码所示。

```csharp
public ActionResult Index(){
   var employees = from e in GetEmployeeList()
   orderby e.ID
   select e;
   return View(employees);
}
```

## 运行与调试

**步骤 15** - 运行此应用程序并将 `/employee` 附加到浏览器中的 URL，然后按 Enter。您将看到以下输出。

![找不到索引视图](img/520beed64fad97cdbe088e64f6781bef.png)

如上面的屏幕截图所示，有一个错误，这个错误实际上是非常具有描述性的，它告诉我们它找不到索引视图。

## 添加视图

**步骤 16** - 因此要添加视图，请在索引操作内右键单击并选择添加视图。

![右键单击索引操作](img/491817a18ab3ece168d19a51f1528eb4.png)

它将显示“添加视图”对话框，并且将添加默认名称。

![添加默认名称](img/22f0baa7ae148a23f13fd9d26e697c07.png)

**步骤 17** - 从模板下拉列表中选择列表，在模型类下拉列表中选择员工，并取消选中“使用布局页面”复选框，然后单击“添加”按钮。它会在此视图中为您添加一些默认代码。

```html
@model IEnumerable<MVCSimpleApp.Models.Employee>
@{
   Layout = null;
}

<!DOCTYPE html>
<html>
   <head>
      <meta name = "viewport" content = "width = device-width" />
      <title>Index</title>
   </head>
   <body>
      <p>@Html.ActionLink("Create New", "Create")</p>
      <table class = "table">
         <tr>
            <th>
               @Html.DisplayNameFor(model => model.Name)
            </th>
            <th>
               @Html.DisplayNameFor(model => model.JoiningDate)
            </th>
            <th>
               @Html.DisplayNameFor(model => model.Age)
            </th>
            <th></th>
         </tr>
         @foreach (var item in Model) {
            <tr>
               <td>
                  @Html.DisplayFor(modelItem => item.Name)
               </td>
               <td>
                  @Html.DisplayFor(modelItem => item.JoiningDate)
               </td>
               <td>
                  @Html.DisplayFor(modelItem => item.Age)
               </td>
               <td>
                  @Html.ActionLink("Edit", "Edit", new { id = item.ID }) |
                  @Html.ActionLink("Details", "Details", new { id = item.ID }) |
                  @Html.ActionLink("Delete", "Delete", new { id = item.ID })
               </td>
            </tr>
         }
      </table>
   </body>
</html>
```

## 查看结果

**步骤 18** - 运行此应用程序，您将收到以下输出。

![员工名单](img/0f08e8688f39b9ddd72510c979a5ec43.png)

将显示员工列表。