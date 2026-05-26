# 实体框架-命令拦截

在 Entity Framework 6.0 中，还有另一个新功能，称为**拦截器**或拦截。拦截代码是围绕拦截接口的概念构建的。例如，`IDbCommandInterceptor` 接口定义了在 EF 调用 `ExecuteNonQuery`、`ExecuteScalar`、`ExecuteReader` 和相关方法之前调用的方法。

- 实体框架可以通过使用拦截来真正发挥作用。使用这种方法，您可以瞬时捕获更多信息，而无需整理代码。
- 要实现这一点，您需要创建自己的自定义拦截器并相应地注册它。
- 一旦创建了实现 `IDbCommandInterceptor` 接口的类，就可以使用 `DbInterception` 类将其注册到实体框架。
- `IDbCommandInterceptor` 接口有六个方法，您需要实现所有这些方法。以下是这些方法的基本实现。

我们看一下下面的代码，其中实现了 `IDbCommandInterceptor` 接口。

```csharp
public class MyCommandInterceptor : IDbCommandInterceptor {

    public static void Log(string comm, string message) {
        Console.WriteLine("Intercepted: {0}, Command Text: {1} ", comm, message);
    }

    public void NonQueryExecuted(DbCommand command, 
        DbCommandInterceptionContext<int> interceptionContext) {
        Log("NonQueryExecuted: ", command.CommandText);
    }

    public void NonQueryExecuting(DbCommand command, 
        DbCommandInterceptionContext<int> interceptionContext) {
        Log("NonQueryExecuting: ", command.CommandText);
    }

    public void ReaderExecuted(DbCommand command, 
        DbCommandInterceptionContext<DbDataReader> interceptionContext) {
        Log("ReaderExecuted: ", command.CommandText);
    }

    public void ReaderExecuting(DbCommand command, 
        DbCommandInterceptionContext<DbDataReader> interceptionContext) {
        Log("ReaderExecuting: ", command.CommandText);
    }

    public void ScalarExecuted(DbCommand command, 
        DbCommandInterceptionContext<object> interceptionContext) {
        Log("ScalarExecuted: ", command.CommandText);
    }

    public void ScalarExecuting(DbCommand command, 
        DbCommandInterceptionContext<object> interceptionContext) {
        Log("ScalarExecuting: ", command.CommandText);
    }
}
```

## 注册拦截器

创建实现一个或多个拦截接口的类后，可以使用 `DbInterception` 类将其注册到 EF，如以下代码所示。

```csharp
DbInterception.Add(new MyCommandInterceptor());
```

拦截器还可以使用基于 `DbConfiguration` 代码的配置在应用程序域级别注册，如以下代码所示。

```csharp
public class MyDBConfiguration : DbConfiguration {
    public MyDBConfiguration() {
        DbInterception.Add(new MyCommandInterceptor());
    }
}
```

您还可以使用代码配置拦截器配置文件。

```xml
<entityFramework>
   <interceptors>
      <interceptor type = "EFInterceptDemo.MyCommandInterceptor, EFInterceptDemo"/>
   </interceptors>
</entityFramework>
```