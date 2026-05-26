# NHibernate - 分析器

在本章中，我们将了解如何检索、更新、创建和删除数据库中的所有记录，以及这些查询到底是如何执行的？

要了解所有这些，我们可以简单地在配置中添加一个选项，该选项将 SQL 记录在控制台中。下面是记录 SQL 查询的简单语句 -

```csharp
x.LogSqlInConsole = true;
```

现在，`NHibernateDemoDB` 数据库中的 `Student` 表中有两条记录。让我们从数据库中检索所有记录，如以下代码所示。

```csharp
using NHibernate.Cfg;
using NHibernate.Dialect;
using NHibernate.Driver;

using System;
using System.Linq;
using System.Reflection;

namespace NHibernateDemoApp {

    class Program {

        static void Main(string[] args) {
            var cfg = new Configuration();

            String Data Source = asia13797\\sqlexpress;
            String Initial Catalog = NHibernateDemoDB;
            String Integrated Security = True;
            String Connect Timeout = 15;
            String Encrypt = False;
            String TrustServerCertificate = False;
            String ApplicationIntent = ReadWrite;
            String MultiSubnetFailover = False;

            cfg.DataBaseIntegration(x => {
                x.ConnectionString = "Data Source + " +
                    "Initial Catalog + Integrated Security + Connect Timeout + Encrypt + " +
                    "TrustServerCertificate + ApplicationIntent + MultiSubnetFailover";

                x.Driver<SqlClientDriver>();
                x.Dialect<MsSql2008Dialect>();
                x.LogSqlInConsole = true;
            });

            cfg.AddAssembly(Assembly.GetExecutingAssembly());
            var sefact = cfg.BuildSessionFactory();

            using (var session = sefact.OpenSession()) {

                using (var tx = session.BeginTransaction()) {
                    Console.WriteLine("\nFetch the complete list again\n");
                    var students = session.CreateCriteria<Student>().List<Student>();

                    foreach (var student in students) {
                        Console.WriteLine("{0} \t{1} \t{2}", student.ID, student.FirstMidName,
                            student.LastName);
                    }

                    tx.Commit();
                }

                Console.ReadLine();
            }
        }
    }
}
```

因此，让我们再次运行该应用程序，您将看到以下输出 -

```
NHibernate: SELECT this_.ID as ID0_0_, this_.LastName as LastName0_0_,
   this_.FirstMidName as FirstMid3_0_0_ FROM Student this_

Fetch the complete list again

3 Allan Bommer
4 Jerry Lewis
```

正如您所看到的，`select` 子句被发送到数据库，它实际上类似于将检索 `ID`、`FirstMidName` 和 `LastName` 的子句。因此，所有这些都被发送到数据库并在那里进行处理，而不是将大量记录带回服务器并在服务器端进行处理。

## NHibernate 分析器

查看这些结果的另一种方法是使用 NHibernate Profiler。NHibernate Profiler 是一个商业工具，但它对于处理 NHibernate 应用程序非常有用。您可以轻松地从 NuGet 将 NHibernate Profiler 安装到您的应用程序中。

让我们通过选择 NuGet Package Manager → Package Manager Console 从“工具”菜单转到 NuGet Manager 控制台。它将打开包管理器控制台窗口。输入以下命令并按 Enter 键。

```
PM> install-package NHibernateProfiler
```

它将安装 NHibernate Profiler 所需的所有二进制文件，成功安装后您将看到以下消息。

![NHibernate 分析器](img/0b511c450ae502bdf2ba24dbd308bd89.png)

安装后，您还将看到 NHibernate Profiler 已启动。它需要许可证才能使用，但出于演示目的，我们可以使用 NHibernate Profiler 的 30 天试用版。

现在，NHibernate Profiler 已针对 Web 应用程序进行了优化，您将看到它在解决方案资源管理器中添加了 `App_Start` 文件夹。为了使所有这些简单，请删除 `App_Start` 文件夹，您还会发现在 `Program` 类的 `Main` 方法的开头添加了一条语句。

```csharp
App_Start.NHibernateProfilerBootstrapper.PreStart();
```

也删除此语句，仅添加一个简单的调用 `NHibernateProfiler.Initialize`，如以下代码所示。

```csharp
using HibernatingRhinos.Profiler.Appender.NHibernate;
using NHibernate.Cfg;
using NHibernate.Dialect;
using NHibernate.Driver;

using System;
using System.Linq;
using System.Reflection;

namespace NHibernateDemoApp {

    class Program {

        static void Main(string[] args) {

            NHibernateProfiler.Initialize();
            var cfg = new Configuration();

            String Data Source = asia13797\\sqlexpress;
            String Initial Catalog = NHibernateDemoDB;
            String Integrated Security = True;
            String Connect Timeout = 15;
            String Encrypt = False;
            String TrustServerCertificate = False;
            String ApplicationIntent = ReadWrite;
            String MultiSubnetFailover = False;

            cfg.DataBaseIntegration(x => {
                x.ConnectionString = "Data Source + " +
                    "Initial Catalog + Integrated Security + Connect Timeout + Encrypt + " +
                    "TrustServerCertificate + ApplicationIntent + MultiSubnetFailover";

                x.Driver<SqlClientDriver>();
                x.Dialect<MsSql2008Dialect>();
                x.LogSqlInConsole = true;
            });

            cfg.AddAssembly(Assembly.GetExecutingAssembly());
            var sefact = cfg.BuildSessionFactory();

            using (var session = sefact.OpenSession()) {

                using (var tx = session.BeginTransaction()) {
                    var students = session.CreateCriteria<Student>().List<Student>();
                    Console.WriteLine("\nFetch the complete list again\n");

                    foreach (var student in students) {
                        Console.WriteLine("{0} \t{1} \t{2}", student.ID, student.FirstMidName,
                            student.LastName);
                    }

                    tx.Commit();
                }

                Console.ReadLine();
            }
        }
    }
}
```

现在，当您运行该应用程序时，它会将数据发送到 NHibernate Profiler 应用程序。

![NHibernate 分析器应用程序](img/62e2da10fb8a205ac5973850c17c7f8a.png)

您可以在这里看到，我们有一个很好的显示，显示我们已经开始事务，SQL 以良好的格式对数据库做了什么。

因此，这对于确定 NHibernate 应用程序内部到底发生了什么非常有用。一旦应用程序达到一定程度的复杂性，您需要更像 SQL Profiler 的东西，但需要了解 NHibernate，那么它就会变得非常有用。