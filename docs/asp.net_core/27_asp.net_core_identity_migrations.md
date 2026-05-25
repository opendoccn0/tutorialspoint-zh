# ASP.NET Core - 身份迁移

* * *

在本章中，我们将讨论身份迁移。在 ASP.NET Core MVC 中，身份验证和身份功能在 Startup.cs 文件中配置。

```
public void ConfigureServices(IServiceCollection services) { 
   services.AddMvc(); 
      services.AddEntityFramework() 
      .AddSqlServer() 
      .AddDbContext<FirstAppDemoDbContext>option.
      UseSqlServer(Configuration["database:connection"]));  

   services.AddIdentity<User, IdentityRole>() 
      .AddEntityFrameworkStores<FirstAppDemoDbContext>(); 
}

```

每当您对实体类之一进行更改或对 DBContext 派生类进行更改时，您很可能必须创建一个新的迁移脚本以应用于数据库并使模式与代码中的内容同步。

我们的应用程序就是这种情况，因为我们现在从 IdentityDbContext 类派生 FirstAppDemoDbContext 类，并且它包含自己的 DbSet，并且它还将创建一个架构来存储有关其管理的实体的所有信息。

```
using Microsoft.AspNet.Identity.EntityFramework; 
using Microsoft.Data.Entity;  

namespace FirstAppDemo.Models { 
   public class FirstAppDemoDbContext : IdentityDbContext<User> { 
      public DbSet<Employee> Employees { get; set; }  

      protected override void OnConfiguring(DbContextOptionsBuilder optionsBuilder) { 
         optionsBuilder.UseSqlServer("Data Source = (localdb)\\MSSQLLocalDB;
            Initial Catalog = FirstAppDemo;Integrated Security = True;
            Connect Timeout = 30;Encrypt = False;
            TrustServerCertificate = True;ApplicationIntent = ReadWrite;
            MultiSubnetFailover = False"); 
      }
   } 
} 

```

现在让我们打开命令提示符并确保我们位于项目的project.json 文件所在的位置。

![命令提示符](img/0563b0cd03b7e6f62d98204dd486ab4b.png)

**我们还可以通过输入dnx ef**来获取实体框架命令。

![Dnx Ef](img/869758eb210f6f78995fc6ba575056bc.png)

我们的project.json 文件有一个部分将这个“ef”关键字与EntityFramework.Commands 进行映射。

```
"commands": { 
   "web": "Microsoft.AspNet.Server.Kestrel", 
   "ef": "EntityFramework.Commands" 
} 

```

我们可以从这里添加迁移。我们还需要为迁移提供一个名称。让我们使用 v2 作为版本 2，然后按 Enter 键。

![V2版本](img/ba686db06f10dff1b72253d377882869.png)

迁移完成后，您的迁移文件夹中将有一个 v2 文件。

![V2文件](img/27b7c9ce707f1849e0e7b95e4ce9e0f4.png)

现在，我们希望通过运行**“dnx ef database update”**命令将该迁移应用到我们的数据库。

![数据库更新](img/dbc7afe2acfb6fe561d608228154e862.png)

实体框架将发现需要应用迁移，并将执行该迁移。

如果您进入 SQL Server 对象资源管理器，您将看到我们之前创建的 Employee 表。您还将看到一些必须存储用户、声明、角色的附加表，以及一些将用户映射到特定角色的映射表。

![附加表](img/ba7ebbf34a03b8f9fb6ed36414345d39.png)

所有这些表都与身份框架提供的实体相关。

让我们快速浏览一下**users 表**。

![用户表](img/fc35b41750c613c64fbd144a608a4d79.png)

现在，您可以看到 AspNetUsers 表中的列包含用于存储我们在继承自的 Identity User 上看到的所有属性的列，以及它的字段（例如 UserName 和 PasswordHash）。因此，您一直在使用一些内置的身份服务，因为它们还包含创建用户和验证用户密码的功能。