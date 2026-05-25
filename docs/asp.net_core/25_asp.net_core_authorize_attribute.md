# ASP.NET Core - 授权属性

* * *

在本章中，我们将讨论授权属性。到目前为止，在我们的应用程序中，我们允许匿名用户执行任何操作。他们可以编辑员工详细信息并查看详细信息，但我们没有创建新员工的功能。让我们首先添加创建功能，然后我们将使用授权属性限制用户访问。

我们需要首先在**Views → Home**文件夹中创建一个新的 MVC 视图页面，并将其命名为 Create.cshtml，然后添加以下代码。

```
@model Employee 
@{ 
   ViewBag.Title = "Create"; 
} 
<h1>Create</h1>  

@using (Html.BeginForm()) { 
   <div> 
      @Html.LabelFor(m => m.Name) 
      @Html.EditorFor(m => m.Name) 
      @Html.ValidationMessageFor(m => m.Name) 
   </div> 

   <div> 
      <input type = "submit" value = "Save" /> 
   </div> 
}

```

现在，我们将在 HomeController 中添加 POST 和 GET 的**操作方法，如以下程序所示。**

```
[HttpGet] 
public ViewResult Create() { 
   return View(); 
}  
[HttpPost] 
public IActionResult Create(EmployeeEditViewModel model) {
   if (ModelState.IsValid) { 
      var employee = new Employee(); 
      employee.Name = model.Name;  
      var context = new FirstAppDemoDbContext(); 

      SQLEmployeeData sqlData = new SQLEmployeeData(context); 
      sqlData.Add(employee);  
      return RedirectToAction("Details", new { id = employee.Id }); 
   } 
   return View(); 
}

```

让我们在 Index.cshtml 文件中添加一个**创建视图**的链接，如以下程序所示。

```
@model HomePageViewModel  
@{  
   ViewBag.Title = "Home"; 
} 
<h1>Welcome!</h1> 

<table> 
   @foreach (var employee in Model.Employees) { 
   <tr> 
      <td>@employee.Name 
         <td> 
            <a asp-controller = "Home" asp-action = "Details" 
               asp-routeid = "@employee.Id">Details</a> 

            <a asp-controller = "Home" asp-action = "Edit" 
               asp-routeid = "@employee.Id">Edit</a> 
         </td> 
      </tr> 
   } 
</table>  

<div> 
   <a asp-action = "Create">Create</a>
</div> 

```

运行应用程序；您将看到以下页面。

![创建页面](img/9c8eb1c862ac0553f7cb34d9dec50efc.png)

在主页上，您将看到“创建”链接。当您单击“创建”链接时，它将带您进入“创建视图”。

![创建链接](img/b89ab06ecc0fee231e809653ee40c5ad.png)

在“名称”字段中输入名称，然后单击“保存”按钮。

![输入名字吉米](img/2545c059d4131f8d14d398d238d51b27.png)

您现在将看到新添加的员工的**详细视图。**让我们单击主页链接。

![欢迎页面](img/4faa1c2147ace279b1fe3e24c791c6db.png)

在这个应用程序中，每个用户都可以创建、编辑员工，并且每个人都可以看到详细视图。我们希望改变这种Behave，以便将来匿名用户只能看到主页上的员工列表，但所有其他操作都需要用户进行身份验证并登录。我们可以通过 Authorize 属性来做到这**一点**。

您可以将 Authorize 属性放置在控制器上或控制器内的各个操作上。

```
[Authorize] 
public class HomeController : Controller { 
   //....  
} 

```

*   当我们将 Authorize 属性放在控制器本身上时，authorize 属性适用于内部的所有操作。

*   除非用户通过授权检查，否则 MVC 框架将不允许请求到达受此属性保护的操作。

*   默认情况下，如果不使用其他参数，则 Authorize 属性将进行的唯一检查是检查以确保用户已登录，以便我们知道他们的身份。

*   但是您可以使用参数来指定您喜欢的任何奇特的自定义授权策略。

*   还有一个**AllowAnonymous**属性。当您想要在控制器上使用授权属性来保护其中的所有操作，但您想要取消保护此单个操作或一两个操作并允许匿名用户访问该特定操作时，此属性非常有用。

```
[AllowAnonymous] 
public ViewResult Index() { 
   var model = new HomePageViewModel(); 

   using (var context = new FirstAppDemoDbContext()) { 
      SQLEmployeeData sqlData = new SQLEmployeeData(context); 
      model.Employees = sqlData.GetAll(); 
   }  
   return View(model); 
} 

```

让我们在我们的应用程序中尝试这些属性。在运行的应用程序中，匿名用户可以编辑员工。

![员工编辑](img/8ae94e98e4ee60ff927bff34e660f199.png)

我们希望改变这一点，并强制用户登录并识别自己的身份，然后才能编辑员工。现在让我们进入 HomeController。我们将在此处限制对一两个操作的访问。我们始终可以将授权属性放置在我们想要保护的特定操作上。我们还可以将Authorize属性放在控制器本身上，这个Authorize属性位于Microsoft.AspNet.Authorization命名空间中。

现在，我们将使用授权属性并强制用户验证自己的身份才能进入除主页之外的此控制器，如以下程序所示。

```
[Authorize] 
public class HomeController : Controller { 
   [AllowAnonymous] 
   public ViewResult Index() { 
      var model = new HomePageViewModel(); 
      using (var context = new FirstAppDemoDbContext()) { 
         SQLEmployeeData sqlData = new SQLEmployeeData(context); 
         model.Employees = sqlData.GetAll(); 
      }  
      return View(model); 
   }  
   public IActionResult Details(int id) {  
      var context = new FirstAppDemoDbContext(); 
      SQLEmployeeData sqlData = new SQLEmployeeData(context); 
      var model = sqlData.Get(id); 

      if (model == null) { 
         return RedirectToAction("Index"); 
      } 
      return View(model); 
   } 
   [HttpGet] 
   public IActionResult Edit(int id) { 
      var context = new FirstAppDemoDbContext(); 
      SQLEmployeeData sqlData = new SQLEmployeeData(context); 
      var model = sqlData.Get(id); 

      if (model == null) { 
         return RedirectToAction("Index"); 
      } 
      return View(model); 
   }  
   [HttpPost] 
   public IActionResult Edit(int id, EmployeeEditViewModel input) { 
      var context = new FirstAppDemoDbContext(); 
      SQLEmployeeData sqlData = new SQLEmployeeData(context); 
      var employee = sqlData.Get(id); 

      if (employee != null && ModelState.IsValid) { 
         employee.Name = input.Name; 
         context.SaveChanges();  
         return RedirectToAction("Details", new { id = employee.Id }); 
      } 
      return View(employee);
   }  
   [HttpGet] 
   public ViewResult Create() { 
      return View(); 
   }  
   [HttpPost] 
   public IActionResult Create(EmployeeEditViewModel model) { 
      if (ModelState.IsValid) { 
         var employee = new Employee(); 
         employee.Name = model.Name;  
         var context = new FirstAppDemoDbContext(); 

         SQLEmployeeData sqlData = new SQLEmployeeData(context); 
         sqlData.Add(employee);  
         return RedirectToAction("Details", new { id = employee.Id }); 
      } 
      return View(); 
   } 
}

```

显示员工列表的主页或**Index.cshtml文件具有****AllowAnonymous 属性**。现在让我们运行您的应用程序。

![允许匿名属性](img/23c8ec5d45668329502d31d2d4626195.png)

按 F12 键将打开**开发人员工具**。现在，转到**“网络”选项卡**。

![网络选项卡](img/60b93957f0ce816fdf840c6d41c6fe0b.png)

我们希望在开发人员工具中观察一些事情，以便我们可以了解事情是如何工作的。当您单击“编辑”链接时，您将看到一个空白页。

![编辑链接](img/12a4f1f95eacd49272bb418d88499283.png)

如果您查看开发人员工具，您将看到从服务器返回的 HTTP 状态代码是**401 状态代码**。

![401 状态代码](img/7056d08787af1ab96c6dddd7326c155d.png)

401 状态代码告诉浏览器该请求因缺少有效的身份验证凭据而不允许通过。这告诉我们 Authorize 属性正在起作用。

同样，当您单击主页上的“创建”链接时，您将看到与以下屏幕截图所示相同的错误。

![同样的错误](img/7d7b5b091cdb8246cd1cd6edfe5ec07c.png)

*   在这里，不好的部分是用户被留在空白页面上，除非他们打开开发人员工具，否则他们可能不知道这是一个身份验证问题。

*   这就是身份框架可以介入并提供帮助的地方。

*   Identity 框架可以检测应用程序的某个部分何时因为不允许用户到达那里而想要返回 401 状态代码，并且 Identity 框架可以将其转换为登录页面并允许用户解决此问题。

*   一旦我们安装并配置了身份框架，我们就会看到它是如何工作的。

*   但现在，我们可以看到**Authorize 属性**正在起作用。