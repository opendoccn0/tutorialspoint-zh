# ASP.NET WP - 数据库

* * *

在本章中，我们将介绍如何使用 ASP.NET 网页 (Razor) 在 WebMatrix 中创建数据库以及如何在页面中显示数据库数据。

*   数据库包含一个或多个包含信息的表，例如客户信息表或学生信息表。

*   在任何给定的表中，您都有几条信息，例如在“客户”表中，将有他们的名字、姓氏和地址等。

*   在大多数数据库表中，有一列包含唯一标识符，也称为主键，例如 CustomerID 或 StudentID 等。

*   主键标识表中的每一行。

## 创建数据库

WebMatrix 提供了一些工具，您可以在其中轻松创建数据库，然后可以在该数据库中添加表。数据库的结构称为数据库的模式。现在让我们打开 WebMatrix 并创建一个新的空站点。

![数据库](img/53ae16cfabf1a2b723464ce5bdcd733d.png)

在站点名称字段中输入**WebPagesCustomers ，然后单击下一步。**

在左侧窗格中，单击数据库，如以下屏幕截图中突出显示的那样。

![网页客户](img/e062621231c3acaf908c19e5262b5ca7.png)

现在您将看到它在功能区中打开与数据库相关的选项。

![新数据库](img/3f1cc1ab89d0ab5106185cf4f63373a0.png)

单击“新建数据库”选项。

![页面客户](img/7a28139382573a74322610bee661f419.png)

您将看到 WebMatrix 创建一个 SQL Server 数据库，该数据库是一个***.sdf文件，与您的站点****WebPagesCustomers.sdf**同名，您也可以重命名该文件。

## 创建表

您可以通过右键单击左侧窗格中的“表”，然后选择“新表”，或者单击功能区中的“新表”选项，轻松在数据库中创建表。

![新表](img/f2621fed91bc2545f5a3d539bfeb3341.png)

现在您可以看到WebMatrix已经打开了表格设计器。

![表格设计师](img/2dd21a4d1eaf9d2f899a2664826c474d.png)

输入表名称，然后输入一些列，然后按 Ctrl+S 保存，如以下屏幕截图所示。

![表名](img/4f3f08f66f5f2f59f892775518d384a4.png)

对于 ID 行集，**是主键吗？**和**是识别吗？**选项更改为“是”（如果不是）。

现在，我们通过单击“数据”选项来输入一些要使用的原始数据，然后输入一些数据，如以下屏幕截图所示。

![首要的关键](img/96f2e77498dc752f4891062691565dfa.png)

## 显示数据库数据

因为我们有一个数据库和一个客户表，并且数据库中也有一些数据。现在我们需要将数据库中的数据显示在网页上。让我们创建一个新的 CSHTML 文件。

![显示数据库](img/7a7dc956a37576181902856431fbaac1.png)

在“名称”字段中输入**ListCustomers.cshtml ，然后单击“确定”。**现在，为了从数据库中检索所有客户，我们将替换 ListCustomers.cshtml 文件中的所有代码，如以下程序所示。

```
@{
   var db = Database.Open("WebPagesCustomers");
   var selectQueryString = "SELECT * FROM Customers ORDER BY FirstName";
}

<!DOCTYPE html>
<html>

   <head>
      <title>Customers List</title>
      <style>
         table, th, td {
            border: solid 1px #bbbbbb;
            border-collapse: collapse;
            padding: 2px;
         }
      </style>
   </head>

   <body>
      <h1>Customers List</h1>
      <table>
         <thead>
            <tr>
               <th>Id</th>
               <th>First Name</th>
               <th>Last Name</th>
               <th>Address</th>
            </tr>
         </thead>

         <tbody>
            @foreach(var row in db.Query(selectQueryString)){
               <tr>
                  <td>@row.ID</td>
                  <td>@row.FirstName</td>
                  <td>@row.LastName</td>
                  <td>@row.Address</td>
               </tr>
            }
         </tbody>
      </table>

   </body>
</html>

```

现在让我们运行应用程序并指定以下 url - **http://localhost:36905/ListCustomers**，您将在网页上看到客户列表，如以下屏幕截图所示。

![客户名单](img/53a65be10cb0fb39301ec8f53b94170f.png)