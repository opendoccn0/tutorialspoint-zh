# ASP.NET Core - 异常

* * *

在本章中，我们将讨论**异常和错误处理**。当 ASP.NET Core 应用程序发生错误时，您可以通过多种方式处理它们。让我们看看可通过诊断包使用的附加中间件。这个中间件将帮助我们处理错误。

为了模拟错误，让我们转到**app.Run**并看看如果我们每次访问这个中间件时都抛出异常，应用程序的Behave如何。

```
using Microsoft.AspNet.Builder; 
using Microsoft.AspNet.Hosting; 
using Microsoft.AspNet.Http; 

using Microsoft.Extensions.DependencyInjection; 
using Microsoft.Extensions.Configuration;  

namespace FirstAppDemo { 
   public class Startup { 
      public Startup() { 
         var builder = new ConfigurationBuilder() 
            .AddJsonFile("AppSettings.json"); 
         Configuration = builder.Build(); 
      }  
      public IConfiguration Configuration { get; set; }  

      // This method gets called by the runtime. 
      // Use this method to add services to the container. 
      // For more information on how to configure your application, 
      // visit http://go.microsoft.com/fwlink/?LinkID=398940 
      public void ConfigureServices(IServiceCollection services) { 
      }  

      // This method gets called by the runtime. 
      // Use this method to configure the HTTP request pipeline.
      public void Configure(IApplicationBuilder app) { 
         app.UseIISPlatformHandler();  
         app.UseRuntimeInfoPage();  

         app.Run(async (context) => { 
            throw new System.Exception("Throw Exception"); 
            var msg = Configuration["message"]; 
            await context.Response.WriteAsync(msg); 
         });  
      }  

      // Entry point for the application. 
      public static void Main(string[] args) => WebApplication.Run<Startup>(args); 
   }   
} 

```

它只会抛出一个带有非常通用消息的异常。保存**Startup.cs**页面并运行您的应用程序。

![通用消息](img/bf57e10cf88fe95c510a924a105443ee.png)

您将看到我们无法加载此资源。存在 HTTP 500 错误、内部服务器错误，这没有多大帮助。获得一些异常信息可能会很好。

让我们添加另一块中间件，即**UseDeveloperExceptionPage**。

```
// This method gets called by the runtime.  
// Use this method to configure the HTTP request pipeline. 
public void Configure(IApplicationBuilder app) { 
   app.UseIISPlatformHandler();  
   app.UseDeveloperExceptionPage(); 
   app.UseRuntimeInfoPage();  

   app.Run(async (context) => { 
      throw new System.Exception("Throw Exception"); 
      var msg = Configuration["message"]; 
      await context.Response.WriteAsync(msg); 
   });  
}

```

*   这个中间件与其他中间件有点不同，其他中间件通常查看传入的请求并对该请求做出一些决定。

*   UseDeveloperExceptionPage 并不关心传入的请求，而是关心管道中稍后发生的事情。

*   它只会调用下一个中间件，但随后它将等待查看管道中稍后的任何内容是否生成异常，如果有异常，该中间件将为您提供一个错误页面，其中包含一些内容有关该异常的附加信息。

现在让我们再次运行该应用程序。它将产生如下屏幕截图所示的输出。

![内部服务器错误](img/a4f2df794f05480d4dbe2a4da3895a51.png)

现在，如果开发中出现错误，您将看到一些您所期望的信息。您还将获得堆栈跟踪，并且可以看到 Startup.cs 的第 37 行引发了未处理的异常。

您还可以查看原始异常详细信息，所有这些信息对于开发人员都非常有用。事实上，我们可能只想在开发人员运行应用程序时显示这些信息。