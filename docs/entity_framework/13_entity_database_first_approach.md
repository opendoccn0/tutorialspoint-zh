# 实体框架 - 数据库优先方法

* * *

在本章中，让我们学习如何使用数据库优先方法创建实体数据模型。

*   数据库优先方法为实体数据模型提供了代码优先和模型优先方法的替代方法。它从项目中的数据库创建模型代码（类、属性、DbContext 等），这些类成为数据库和控制器之间的链接。

*   数据库优先方法从现有数据库创建实体框架。我们使用所有其他功能，例如模型/数据库同步和代码生成，就像我们在模型优先方法中使用它们一样。

让我们举一个简单的例子。我们已经有一个包含 3 个表的数据库，如下图所示。

![新控制台项目](img/7ebbb5f3d30a0506e00d427f3de810ca.png)

**步骤 1** - 让我们创建一个名为 DatabaseFirstDemo 的新控制台项目。

**步骤 2** - 要创建模型，首先右键单击解决方案资源管理器中的控制台项目，然后选择添加 → 新项目...

![创建模型](img/5ebafc0daaadd6b33237ce7543bc3fe9.png)

**步骤 3** - 从中​​间窗格中选择 ADO.NET 实体数据模型，然后在名称字段中输入名称 DatabaseFirstModel。

**步骤 4** - 单击“添加”按钮，这将启动“实体数据模型向导”对话框。

![型号内容](img/efc0a1603d67837b57dad2882621a991.png)

**步骤 5** - 从数据库中选择 EF Designer，然后单击“下一步”按钮。

![实体模型向导](img/fe5b1a2313b0365e9e713be82117d1d1.png)

**步骤 6** - 选择现有数据库并单击下一步。

![现有数据库](img/31e8743b066ed92df3170a121d9b75f7.png)

**步骤 7** - 选择 Entity Framework 6.x 并单击下一步。

![实体框架](img/e185612241539db92c8d9e15580197d9.png)

**步骤 8** - 选择要包含的所有表视图和存储过程，然后单击完成。

您将看到实体模型和 POCO 类是从数据库生成的。

![POCO 类](img/a3cf220e8aad77a92b99e0bdb5717544.png)

现在让我们通过在program.cs 文件中编写以下代码来从数据库中检索所有学生。

```
using System;
using System.Linq;

namespace DatabaseFirstDemo {

   class Program {

      static void Main(string[] args) {

         using (var db = new UniContextEntities()) {

            var query = from b in db.Students
               orderby b.FirstMidName select b;

            Console.WriteLine("All All student in the database:");

            foreach (var item in query) {
               Console.WriteLine(item.FirstMidName +" "+ item.LastName);
            }

            Console.WriteLine("Press any key to exit...");
            Console.ReadKey();
         }
      }
   }
}

```

执行上述程序时，您将收到以下输出 -

```
All student in the database:
Ali Khan
Arturo   finand
Bill Gates
Carson Alexander
Gytis Barzdukas
Laura Norman
Meredith Alonso
Nino Olivetto
Peggy Justice
Yan Li
Press any key to exit...

```

当执行上述程序时，您将看到先前输入数据库中的所有学生的姓名。

我们建议您逐步执行上述示例，以便更好地理解。