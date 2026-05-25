# NHibernate - 配置

* * *

在本章中，我们将了解 NHibernate 配置。我们有不同的方法来配置 NHibernate。它分为两个主要组

*   基于 XML 的配置
*   基于代码的配置

## 基于代码的配置

基于代码的配置内置于 NHibernate 中。它是在 NHibernate 3 周围引入的，到目前为止我们已经使用了代码库配置。

```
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
   x.LogSqlInConsole = true; 
}); 

cfg.AddAssembly(Assembly.GetExecutingAssembly());

```

所有配置均在 C# 代码中指定。您可以在这里看到我们已经获得了新的配置对象，然后我们使用NHibernate 3.1 引入的**loquacious 配置来配置数据库。**我们正在使用什么连接字符串，我们正在连接到什么数据库以及要使用的方言。我们还将映射程序集直接添加到此处。

## 基于 XML 的配置

如果您使用基于 XML 的配置，则可以使用**hibernate.cfg.xml**文件，该文件只是使用 NHibernate 架构的独立 xml 文件，或者您可以将该 NHibernate 特定配置嵌入到您的 app 或**web.cfg**中。hibernate.cfg.xml 名称是默认名称，但我们也可以为该 xml 文件使用任意名称。

让我们通过向 NHibernateDemoApp 项目添加一个新的 xml 文件并将其命名为 hibernate.cfg.xml 来了解基于 XML 的配置。

将以下信息输入到 hibernate.cfg.xml 文件中。

```
<?xml version = "1.0" encoding = "utf-8" ?> 
<hibernate-configuration xmlns = "urn:nhibernate-configuration-2.2"> 
   <session-factory> 

      <property name = "connection.connection_string">
         Data Source = asia13797\\sqlexpress;
         Initial Catalog = NHibernateDemoDB;
         Integrated Security = True;
         Connect Timeout = 15;
         Encrypt = False;
         TrustServerCertificate = False;
         ApplicationIntent = ReadWrite;
         MultiSubnetFailover = False;
      </property> 

      <property name = "connection.driver_class">
         NHibernate.Driver.SqlClientDriver
      </property> 

      <property name = "dialect">
         NHibernate.Dialect.MsSql2008Dialect
      </property> 

      <mapping assembly = "NHibernateDemoApp"/>

   </session-factory> 

</hibernate-configuration>

```

正如您在上面的 xml 文件中看到的，我们指定了与 C# 中提到的相同配置。

现在让我们在 Program.cs 文件中对此配置进行评论，并调用**Configure()**方法，该方法将加载**hibernate.cfg.xml**文件，如下所示。

```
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

         //cfg.DataBaseIntegration(x =>

         //{ 
            // x.ConnectionString = "Data Source = asia13797;\\sqlexpress
            Initial Catalog = NHibernateDemoDB;
            Integrated Security = True;
            Connect Timeout = 15;
            Encrypt =False;
            TrustServerCertificate = False;
            ApplicationIntent = ReadWrite;
            MultiSubnetFailover = False"; 

            // x.Driver<SqlClientDriver>(); 
            // x.Dialect<MsSql2008Dialect>(); 
            // x.LogSqlInConsole = true; 
         //}); 

         //cfg.AddAssembly(Assembly.GetExecutingAssembly());

         cfg.Configure();
         var sefact = cfg.BuildSessionFactory();

         using (var session = sefact.OpenSession()) { 

            using (var tx = session.BeginTransaction()) { 
               var students = session.CreateCriteria<Student>().List<Student>(); 
               Console.WriteLine("\nFetch the complete list again\n"); 

               foreach (var student in students) { 
                  Console.WriteLine("{0} \t{1} \t{2} \t{3}", student.ID,
                     student.FirstName, student.LastName, student.AcademicStanding); 
               } 

               tx.Commit(); 
            } 

            Console.ReadLine(); 
         } 
      } 
   } 
}

```

让我们再次运行您的应用程序，您将看到相同的输出。

```
Fetch the complete list again

1 Allan Bommer Excellent
2 Jerry Lewis Good

```