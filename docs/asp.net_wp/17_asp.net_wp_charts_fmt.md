# ASP.NET WP - 图表

在本章中，我们将介绍图表助手以及如何在图表上显示数据。在上一章中，我们在 `WebGrid` 帮助器上显示了数据。**图表助手**可用于以**图形格式**显示数据。

*   图表助手可以渲染以各种图表类型显示数据的图像。
*   它还可以支持不同的格式和标签选项。
*   它能够渲染超过 30 种 Microsoft Office 中常见的图表，例如**面积图、条形图、柱形图**等。
*   图表显示数据和附加元素，例如**图例、轴、系列**等。
*   图表中显示的数据可以来自数组、数据库返回的结果或 XML 文件中的数据。

## 如何在图表上显示数据？

让我们看一个简单的示例，在该示例中我们将在图表上显示数据。所以首先我们需要创建一个新的 CSHTML 文件。

![数据图表](img/15bf98736f86ba7748ca812124331a69.png)

在名称字段中输入 `Charts.cshtml` 并单击“确定”，然后替换 `Charts.cshtml` 文件中的以下代码。

```
@{
   var myChart = new Chart(width: 600, height: 400)
   .AddTitle("Student Marks (%)")
   .AddSeries(
      name: "Student",
      xValue: new[] { "Allan", "Mark", "Ali", "Kerry", "Steve" },
      yValues: new[] { "79", "53", "73", "81", "43" })
   .Write();
}
```

正如您在上面的代码中看到的，首先它将创建一个新图表并设置其宽度和高度。

```
var myChart = new Chart(width: 600, height: 400)
```

您可以使用 `AddTitle()` 方法指定图表标题，如以下代码所示。

```
.AddTitle("Student Marks (%)")
```

`AddSeries()` 方法可用于添加数据，然后将值分配给 `AddSeries()` 方法的 `xValue` 和 `yValues` 参数。`name` 参数显示在图表图例中。

```
.AddSeries(
   name: "Student",
   xValue: new[] { "Allan", "Mark", "Ali", "Kerry", "Steve" },
   yValues: new[] { "79", "53", "73", "81", "43" })
```

`xValue` 参数包含将沿图表的水平轴显示的数据数组，而 `yValues` 参数包含将用于绘制图表的垂直点的数据数组。

`Write()` 方法实际上呈现图表。在本例中，由于您没有指定图表类型，图表助手将呈现其默认图表，即柱形图。

现在让我们运行您的应用程序并指定以下 url - `http://localhost:36905/charts`，您将看到以下网页。

![图表](img/44c3bbab730c1f95df2edf69f6c24f6c.png)

### 使用数据库查询显示图表数据

现在让我们看另一个示例，其中我们将使用数据库查询来检索数据，然后该数据将显示在图表上。因此，首先我们需要将另一个 `Student` 表添加到我们的数据库中，如下面的屏幕截图所示。

![检索数据](img/ddfdd7ef0b609bbfb0bf4f1543ec3e2a.png)

现在让我们向 `Students` 表添加一些数据，如以下屏幕截图所示。

![学生桌](img/171f4c5adb407b76639aedda972bb995.png)

如您所见，现在我们有了学生数据。

现在，为了在图表上显示此数据，让我们创建一个新的 CSHTML 文件。

![图表数据](img/f371d106e11a04511cbd436e9a4b10b5.png)

在“名称”字段中输入 `ChartDataUsingDB.cshtml`，然后单击“确定”，然后替换 `ChartDataUsingDB.cshtml` 文件中的所有代码。

```
@{
   var db = Database.Open("WebPagesCustomers");
   var data = db.Query("SELECT FirstName, Marks FROM Students");
   var myChart = new Chart(width: 600, height: 400)
   .AddTitle("Student Marks")
   .DataBindTable(dataSource: data, xField: "FirstName")
   .Write();
}
```

正如您在上面的代码中看到的，首先它将打开 `WebPagesCustomers` 数据库，然后将其分配给名为 `db` 的变量。

```
var db = Database.Open("WebPagesCustomers");
```

接下来创建一个简单的 SQL 查询，将从 `Students` 表中检索 `FirstName` 和 `Marks`。

```
var data = db.Query("SELECT FirstName, Marks FROM Students");
```

然后创建一个新图表，并通过调用图表的 `DataBindTable()` 方法将数据库查询传递给它。

```
var myChart = new Chart(width: 600, height: 400)
   .AddTitle("Student Marks")
   .DataBindTable(dataSource: data, xField: "FirstName")
   .Write();
```

该方法有两个参数：
*   `dataSource` 参数用于查询中的数据。
*   `xField` 参数允许您设置哪个数据列用于图表的 x 轴。

现在让我们运行这个应用程序并指定以下 url - `http://localhost:36905/ChartDataUsingDB`，您将看到以下网页。

![图表数据](img/e5fb547593a5d55db7f09edbadf227ec.png)

您可以使用 `AddSeries()` 方法代替 `DataBindTable()`，还可以在 `AddSeries()` 方法中指定图表类型参数，如以下代码所示。

```
@{
   var db = Database.Open("WebPagesCustomers");
   var data = db.Query("SELECT FirstName, Marks FROM Students");
   var myChart = new Chart(width: 600, height: 400)
      .AddTitle("Student Marks")
      .AddSeries("Default", chartType: "Pie",
      xValue: data, xField: "FirstName",
      yValues: data, yFields: "Marks")
      .Write();
}
```

现在让我们再次运行应用程序并指定以下 url - `http://localhost:36905/ChartDataUsingDB`，您将看到以下网页。

![指定主题](img/5a23ef7449c0c8b94a648b6db5c95c5d.png)

### 更改图表主题

您还可以通过在创建图表时简单地指定主题参数来更改图表的主题，如以下代码中所述。

```
var myChart = new Chart(width: 600, height: 400, theme: ChartTheme.Green)
```

现在让我们再次运行该应用程序并指定以下 url - `http://localhost:36905/ChartDataUsingDB`，您将看到以下网页。

![图表数据使用](img/86716042116349d3ba14a48de47da258.png)