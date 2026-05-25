# NHibernate - 标准查询

* * *

在本章中，我们将介绍条件查询机制。NHibernate **Query by Criteria API** 允许您通过在运行时操作条件对象来构建查询。

*   这种方法允许您动态指定约束，而无需直接字符串操作，但它不会失去 HQL 的太多灵活性或强大功能。

*   另一方面，以条件表示的查询通常比以 HQL 表示的查询可读性较差。

*   经典的条件语法是基于对象的查询 API，如以下程序所示。

```
var customers = session.CreateCriteria<Customer>().Add(Restrictions.Like("FirstName", "H%"));

```

*   正如您所看到的，我们正在执行一个会话，为客户创建条件，现在我们正在向该查询添加限制对象。

*   这对于用户可以选择某些选项但不能选择其他选项的查询页面很有用。

*   将查询构建为类似树的查询结构比在 HQL 或 LINQ 中更容易，在 HQL 或 LINQ 中，您可以在 WHERE 子句中使用 AND 或 OR。

*   使用这些条件对象添加额外的限制会更容易。

**让我们看一个简单的示例，在该示例中，我们将创建一个查询并通过createCriteria**访问条件 API，然后添加一个限制，即名字以 H 开头。

```
using System; 
using System.Data; 
using System.Linq; 
using System.Reflection; 

using HibernatingRhinos.Profiler.Appender.NHibernate; 
using NHibernate.Cfg; 
using NHibernate.Criterion; 
using NHibernate.Dialect; 
using NHibernate.Driver; 
using NHibernate.Linq; 

namespace NHibernateDemo {

   internal class Program { 

      private static void Main() { 

         var cfg = ConfigureNHibernate(); 
         var sessionFactory = cfg.BuildSessionFactory();
         using(var session = sessionFactory.OpenSession()) 

         using(var tx = session.BeginTransaction()) { 
            var customers = session.CreateCriteria<Customer>() 
               .Add(Restrictions.Like("FirstName", "H%")); 

            foreach (var customer in customers.List<Customer>()) { 
               Console.WriteLine(customer); 
            } 

            tx.Commit(); 
         }

         Console.WriteLine("Press <ENTER> to exit..."); 
         Console.ReadLine(); 
      } 

      private static Configuration ConfigureNHibernate() {

         NHibernateProfiler.Initialize(); 
         var cfg = new Configuration(); 

         cfg.DataBaseIntegration(x => { 
            x.ConnectionStringName = "default"; 
            x.Driver<SqlClientDriver>(); 
            x.Dialect<MsSql2008Dialect>(); 
            x.IsolationLevel = IsolationLevel.RepeatableRead; 
            x.Timeout = 10; 
            x.BatchSize = 10; 
         }); 

         cfg.SessionFactory().GenerateStatistics();
         cfg.AddAssembly(Assembly.GetExecutingAssembly()); 
         return cfg; 
      } 
   } 
}

```

编译并执行上述代码后，您将看到以下输出。

```
Herman Crooks (4ead3480-6bce-11e1-b15c-6cf049ee52be)
   Points: 74
   HasGoldStatus: True
   MemberSince: 12/3/2010 12:00:00 AM (Utc)
   CreditRating: Neutral
   AverageRating: 0

   Orders:
      Order Id: 4ead3480-6bce-11e1-b15d-6cf049ee52be
      Order Id: 4ead3480-6bce-11e1-b15e-6cf049ee52be
      Order Id: 4ead3480-6bce-11e1-b15f-6cf049ee52be
      Order Id: 4ead3480-6bce-11e1-b160-6cf049ee52be
      Order Id: 4ead3480-6bce-11e1-b161-6cf049ee52be
      Order Id: 4ead3480-6bce-11e1-b162-6cf049ee52be
      Order Id: 4ead3480-6bce-11e1-b163-6cf049ee52be

Hudson Bins (4ec03f80-6bce-11e1-b2b7-6cf049ee52be)
   Points: 56
   HasGoldStatus: False
   MemberSince: 10/20/2008 12:00:00 AM (Utc)
   CreditRating: Terrible
   AverageRating: 0

   Orders:
      Order Id: 4ec03f80-6bce-11e1-b2b8-6cf049ee52be
      Order Id: 4ec03f80-6bce-11e1-b2b9-6cf049ee52be
      Order Id: 4ec03f80-6bce-11e1-b2ba-6cf049ee52be
      Order Id: 4ec03f80-6bce-11e1-b2bb-6cf049ee52be
      Order Id: 4ec03f80-6bce-11e1-b2bc-6cf049ee52be
      Order Id: 4ec03f80-6bce-11e1-b2bd-6cf049ee52be
      Order Id: 4ec03f80-6bce-11e1-b2be-6cf049ee52be
      Order Id: 4ec03f80-6bce-11e1-b2bf-6cf049ee52be

Hettie Feest (4ec50240-6bce-11e1-b300-6cf049ee52be)
   Points: 82
   HasGoldStatus: False
   MemberSince: 4/10/2009 12:00:00 AM (Utc)
   CreditRating: Neutral
   AverageRating: 0

   Orders:
      Order Id: 4ec50240-6bce-11e1-b301-6cf049ee52be
      Order Id: 4ec50240-6bce-11e1-b302-6cf049ee52be
      Order Id: 4ec50240-6bce-11e1-b303-6cf049ee52be

Press <ENTER> to exit…

```

让我们看一下另一个简单的示例，其中我们将检索名字等于“Laverne”的客户

```
using System; 
using System.Data; 
using System.Linq; 
using System.Reflection; 

using HibernatingRhinos.Profiler.Appender.NHibernate; 
using NHibernate.Cfg; 
using NHibernate.Criterion; 
using NHibernate.Dialect; 
using NHibernate.Driver; 
using NHibernate.Linq;

namespace NHibernateDemo { 

   internal class Program { 

      private static void Main() { 

         var cfg = ConfigureNHibernate(); 
         var sessionFactory = cfg.BuildSessionFactory();
         using(var session = sessionFactory.OpenSession()) 

         using(var tx = session.BeginTransaction()) { 
            var customers = session.CreateCriteria<Customer>() 
               .Add(Restrictions.Eq("FirstName", "Laverne")) .List<Customer>(); 

            foreach (var customer in customers) {
               Console.WriteLine(customer); 
            } 

            tx.Commit(); 
         }

         Console.WriteLine("Press <ENTER> to exit..."); 
         Console.ReadLine(); 
      }

      private static Configuration ConfigureNHibernate() {

         NHibernateProfiler.Initialize(); 
         var cfg = new Configuration(); 

         cfg.DataBaseIntegration(x => { 
            x.ConnectionStringName = "default"; 
            x.Driver<SqlClientDriver>(); 
            x.Dialect<MsSql2008Dialect>(); 
            x.IsolationLevel = IsolationLevel.RepeatableRead; 
            x.Timeout = 10; 
            x.BatchSize = 10; 
         }); 

         cfg.SessionFactory().GenerateStatistics();
         cfg.AddAssembly(Assembly.GetExecutingAssembly()); 
         return cfg; 
      } 
   } 
}

```

让我们再次运行该应用程序，您将看到以下输出。

```
Laverne Hegmann (4e97c816-6bce-11e1-b095-6cf049ee52be)
   Points: 74
   HasGoldStatus: True
   MemberSince: 4/4/2009 12:00:00 AM (Utc)
   CreditRating: Neutral
   AverageRating: 0

   Orders:
      Order Id: 4ea14d96-6bce-11e1-b095-6cf049ee52be
      Order Id: 4ea14d96-6bce-11e1-b096-6cf049ee52be
      Order Id: 4ea14d96-6bce-11e1-b097-6cf049ee52be
      Order Id: 4ea14d96-6bce-11e1-b098-6cf049ee52be

Press <ENTER> to exit...

```

现在，标准 API 的主要缺点之一是属性名称中的这些不透明字符串。因此，如果第一个名称被重构为其他名称，重构工具不一定会拾取不透明字符串。