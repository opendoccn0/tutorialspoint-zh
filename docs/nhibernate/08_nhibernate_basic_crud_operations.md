# NHibernate - 基本 CRUD 操作

* * *

在本章中，我们将介绍基本的**CRUD 操作**。现在我们的系统已准备好启动，因为我们已经成功实现了我们的域 Student 类，我们还定义了映射文件并配置了 NHibernate。我们现在可以使用一些查询来执行 CRUD 操作。

## 创建数据

**正如您所看到的， NHibernateDemoDB**数据库中的 Student 表中没有数据。

![NHibernate 演示数据库](img/af3ea3709f811d00f906df3be9208398.png)

因此，要添加一些数据，我们需要执行**添加/创建**操作，如下所示。

```
using (var session = sefact.OpenSession()) { 

   using (var tx = session.BeginTransaction()) { 

      var student1 = new Student { 
         ID = 1, 
         FirstMidName = "Allan", 
         LastName = "Bommer" 
      }; 

      var student2 = new Student { 
         ID = 2, 
         FirstMidName = "Jerry", 
         LastName = "Lewis" 
      }; 

      session.Save(student1); 
      session.Save(student2); 
      tx.Commit(); 
   } 

   Console.ReadLine(); 
}

```

**正如你所看到的，我们创建了两个学生，然后调用OpenSession**的 Save() 方法，然后调用**BeginTransaction**的 Commit() 方法。**这是Program.cs**文件中的完整实现

```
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

         cfg.DataBaseIntegration(x = > { x.ConnectionString = "Data Source + 
            Initial Catalog + Integrated Security + Connect Timeout + Encrypt +
            TrustServerCertificate + ApplicationIntent + MultiSubnetFailover"; 

            x.Driver<SqlClientDriver>(); 
            x.Dialect<MsSql2008Dialect>(); 
         }); 

         cfg.AddAssembly(Assembly.GetExecutingAssembly()); 
         var sefact = cfg.BuildSessionFactory(); 

         using (var session = sefact.OpenSession()) { 

            using (var tx = session.BeginTransaction()) { 

               var student1 = new Student { 
                  ID = 1,  
                  FirstMidName = "Allan", 
                  LastName = "Bommer" 
               }; 

               var student2 = new Student { 
                  ID = 2, 
                  FirstMidName = "Jerry", 
                  LastName = "Lewis" 
               }; 

               session.Save(student1); 
               session.Save(student2); 
               tx.Commit();
            } 

            Console.ReadLine(); 
         } 
      } 
   } 
}

```

现在让我们运行这个应用程序，然后转到 SQL Server 对象资源管理器并刷新数据库。您将看到上面的两个学生现在已添加到 NHibernateDemoDB 数据库的 Student 表中。

![SQL服务器对象](img/394a20e285ef8a8cbd881bda4a9cfd2d.png)

## 从学生表中读取数据

您可以看到现在学生表中有两条记录。要从表中读取这些记录，我们需要调用OpenSession 的**CreateCriteria()**，如以下代码所示。

```
using (var session = sefact.OpenSession()) { 

   using (var tx = session.BeginTransaction()) { 
      var students = session.CreateCriteria<Student>().List<Student>(); 

      foreach (var student in students) { 
         Console.WriteLine("{0} \t{1} \t{2}", 
            student.ID,student.FirstMidName, student.LastName); 
      } 

      tx.Commit(); 
   } 

   Console.ReadLine(); 
}

```

因此，如果您想要记录列表，那么我们可以简单地说“学生”类型的列表。

现在对所有学生使用**foreach**并在控制台上打印 ID、 **FirstMidName**和**LastName 。**现在，让我们再次运行该应用程序，您将在控制台窗口上看到以下输出。

```
1 Allan Bommer
2 Jerry Lewis

```

您还可以使用以下代码通过在 OpenSession 的**Get()**方法中指定 ID 来检索任何记录。

```
using (var session = sefact.OpenSession()) { 

   using (var tx = session.BeginTransaction()) { 
      var students = session.CreateCriteria<Student>().List<Student>(); 

      foreach (var student in students) { 
         Console.WriteLine("{0} \t{1} \t{2}", student.ID, 
            student.FirstMidName, student.LastName); 
      }

      var stdnt = session.Get<Student>(1); 
      Console.WriteLine("Retrieved by ID"); 
      Console.WriteLine("{0} \t{1} \t{2}", stdnt.ID, 
         stdnt.FirstMidName, stdnt.LastName); 
      tx.Commit();
   } 

   Console.ReadLine(); 
}

```

现在，当您运行应用程序时，您将看到以下输出。

```
1 Allan Bommer
2 Jerry Lewis
Retrieved by ID
1 Allan Bommer

```

## 更新记录

要更新表中的记录，我们需要首先获取该特定记录，然后通过调用OpenSession 的**Update()**方法来更新该记录，如以下代码所示。

```
using (var session = sefact.OpenSession()) { 

   using (var tx = session.BeginTransaction()) { 
      var students = session.CreateCriteria<Student>().List<Student>(); 

      foreach (var student in students) { 
         Console.WriteLine("{0} \t{1} \t{2}", student.ID, 
            student.FirstMidName, student.LastName); 
      }

      var stdnt = session.Get<Student>(1); 
      Console.WriteLine("Retrieved by ID"); 
      Console.WriteLine("{0} \t{1} \t{2}", stdnt.ID, stdnt.FirstMidName, stdnt.LastName);

      Console.WriteLine("Update the last name of ID = {0}", stdnt.ID); 
      stdnt.LastName = "Donald"; 
      session.Update(stdnt); 
      Console.WriteLine("\nFetch the complete list again\n"); 

      foreach (var student in students) { 
         Console.WriteLine("{0} \t{1} \t{2}", student.ID, 
            student.FirstMidName, student.LastName); 
      } 

      tx.Commit();
   } 

   Console.ReadLine();
}

```

现在，当您运行应用程序时，您将看到以下输出。

```
1 Allan Bommer
2 Jerry Lewis
Retrieved by ID
1 Allan Bommer
Update the last name of ID = 1
Fetch the complete list again
1 Allan Donald
2 Jerry Lewis

```

如您所见，ID 等于 1 的 LastName 从 Bommer 更新为 Donald。

## 删除记录

要从表中删除任何记录，我们需要首先获取该特定记录，然后通过调用OpenSession 的**Delete()**方法删除该记录，如以下代码所示。

```
using (var session = sefact.OpenSession()) { 

   using (var tx = session.BeginTransaction()) { 
      var students = session.CreateCriteria<Student>().List<Student>();

      foreach (var student in students) { 
         Console.WriteLine("{0} \t{1} \t{2}", student.ID, 
            student.FirstMidName, student.LastName); 
      }

      var stdnt = session.Get<Student>(1); 
      Console.WriteLine("Retrieved by ID"); 
      Console.WriteLine("{0} \t{1} \t{2}", stdnt.ID, stdnt.FirstMidName, stdnt.LastName);

      Console.WriteLine("Delete the record which has ID = {0}", stdnt.ID); 
      session.Delete(stdnt);
      Console.WriteLine("\nFetch the complete list again\n"); 

      foreach (var student in students) { 
         Console.WriteLine("{0} \t{1} \t{2}", student.ID, student.FirstMidName, 
            student.LastName); 
      } 

      tx.Commit();
   } 

   Console.ReadLine(); 
}

```

现在，当您运行应用程序时，您将看到以下输出。

```
1 Allan Donald
2 Jerry Lewis
Retrieved by ID
1 Allan Bommer
Delete the record which has ID = 1
Fetch the complete list again
2 Jerry Lewis

```

正如您所看到的，ID 等于 1 的记录在数据库中不再可用。您还可以在 SQL Server 对象资源管理器中查看数据库。

![对象浏览器](img/e1c5d18f54a86ccd544bae00b5b2c0c9.png)