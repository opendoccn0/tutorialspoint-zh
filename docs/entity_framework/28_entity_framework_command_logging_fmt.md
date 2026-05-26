# 实体框架 - 命令日志记录

在 Entity Framework 6.0 中，引入了一项新功能，称为``Logging SQL``。使用实体框架时，它向数据库发送命令或等效的 SQL 查询以执行 CRUD（创建、读取、更新和删除）操作。

*   实体框架的此功能是捕获实体框架内部生成的等效 SQL 查询并将其作为输出提供。
*   在 Entity Framework 6 之前，每当需要跟踪数据库查询和命令时，开发人员别无选择，只能使用某些第三方跟踪实用程序或数据库跟踪工具。
*   在实体框架 6 中，此新功能通过记录实体框架执行的所有操作提供了一种简单的方法。
*   实体框架执行的所有活动均使用``DbContext.Database.Log``进行记录。

让我们看一下下面的代码，其中将新学生添加到数据库中。

```csharp
class Program {
    static void Main(string[] args) {
        using (var context = new UniContextEntities()) {
            context.Database.Log = Console.Write;

            // Create a new student and save it
            context.Students.Add(new Student {
                FirstMidName = "Salman", 
                LastName = "Khan", 
                EnrollmentDate = DateTime.Parse(DateTime.Today.ToString())
            });

            context.SaveChanges();
            Console.ReadKey();
        }
    }
}
```

当执行上述代码时，您将收到以下输出，这实际上是上述代码中 EF 执行的所有活动的日志。

```
Opened connection at 10/28/2015 6:27:35 PM +05:00
Started transaction at 10/28/2015 6:27:35 PM +05:00
INSERT [dbo].[Student]([LastName], [FirstMidName], [EnrollmentDate])
VALUES (@0, @1, @2)
SELECT [ID]
FROM [dbo].[Student]
WHERE @@ROWCOUNT > 0 AND [ID] = scope_identity()
-- @0: 'Khan' (Type = String, Size = -1)
-- @1: 'Salman' (Type = String, Size = -1)
-- @2: '10/28/2015 12:00:00 AM' (Type = DateTime)
-- Executing at 10/28/2015 6:27:35 PM +05:00
-- Completed in 5 ms with result: SqlDataReader
Committed transaction at 10/28/2015 6:27:35 PM +05:00
Closed connection at 10/28/2015 6:27:35 PM +05:00
```

设置``Log``属性后，将记录以下活动：

*   用于所有不同类型命令的 SQL，例如查询，包括作为``SaveChanges``的一部分生成的插入、更新和删除
*   参数
*   命令是否异步执行
*   指示命令开始执行时间的时间戳
*   命令成功完成或失败
*   结果值的一些指示
*   执行命令所花费的大约时间

## 登录到其他地方

如果您已经有一些日志记录框架并且它定义了日志记录方法，那么您也可以将其记录到其他地方。

让我们看一下下面的示例，其中我们有另一个类``MyLogger``。

```csharp
class Program {
    static void Main(string[] args) {
        using (var context = new UniContextEntities()) {
            context.Database.Log = s ⇒ MyLogger.Log("EFLoggingDemo", s);

            // Create a new student and save it
            context.Students.Add(new Student {
                FirstMidName = "Salman", 
                LastName = "Khan", 
                EnrollmentDate = DateTime.Parse(DateTime.Today.ToString())
            });

            context.SaveChanges();
            Console.ReadKey();
        }
    }
}

public class MyLogger {
    public static void Log(string application, string message) {
        Console.WriteLine("Application: {0}, EF Message: {1} ", application, message);
    }
}
```

我们建议您逐步执行上述示例，以便更好地理解。