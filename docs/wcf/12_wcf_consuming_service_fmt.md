# WCF - 使用 WCF 服务

WCF 服务允许其他应用程序访问或使用它们。根据托管类型，可以通过多种方式使用 WCF 服务。在这里，我们将解释为以下每个流行托管选项使用 WCF 服务的分步方法：

*   使用 IIS 5/6 中托管的 WCF 服务
*   使用自托管的 WCF 服务
*   使用 Windows 激活服务中托管的 WCF 服务
*   使用 Windows 服务中托管的 WCF 服务

## 使用 IIS 5/6 中托管的 WCF 服务

下面详细讨论 IIS 5/6 中托管的 WCF 服务的消费过程。此外，讨论还包括如何创建代理和控制台应用程序。

### 步骤 1 - 创建代理

一旦服务托管在 IIS 中，我们就必须在客户端应用程序中使用它。在创建客户端应用程序之前，我们需要为服务创建代理。客户端应用程序使用此代理与服务进行交互。要创建代理，请运行 Visual Studio 2008 命令提示符。使用服务实用程序，我们可以创建代理类及其配置信息。

```
svcutil http://localhost/IISHostedService/Service.svc
```

![Wcf 使用服务 IIS 1](img/7d9f18eb745b5e2025bbacff0841badb.png)

执行该命令后，我们将在默认位置生成两个文件。

*   `MyService.cs` - WCF 服务的代理类
*   `output.config` - 有关服务的配置信息

### 步骤 2 - 创建控制台应用程序

现在，我们将开始使用 Visual Studio 2008（客户端应用程序）创建控制台应用程序。

![Wcf 使用服务 IIS 2](img/98593cb149e78e040146ef521a277824.png)

### 步骤 3 - 添加引用

添加引用“System.ServiceModel”；这是 WCF 的核心 dll。

### 步骤 4 - 创建代理类代码

```csharp
using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;

namespace MyServiceClient {
   class Program {
      static void Main(string[] args) {
         // Creating Proxy for the MyService
         ServiceClient client = new ServiceClient();
         Console.WriteLine("Client calling the service...");
         Console.WriteLine("Hello Ram");
         Console.Read();
      }
   }
}
```

输出如下：

![Wcf 使用服务 IIS 4](img/e5eceefd62d40e06e3f9abdb2f4c707e.png)

## 使用自托管 WCF 服务

这里逐步解释了使用自托管 WCF 服务的整个过程，并在必要时提供了充足的编码和屏幕截图。

### 步骤 1 - 创建代理类

服务已托管，现在我们需要为客户端实现代理类。创建代理有多种不同的方法。

*   使用 `SvcUtil.exe`，我们可以创建代理类及其带有端点的配置文件。
*   将服务引用添加到客户端应用程序。
*   实现 `ClientBase<T>` 类

在这三种方法中，实现 `ClientBase<T>` 是最佳实践。如果您使用其他两种方法，则每次在 Service 实现中进行任何更改时，我们都需要创建一个代理类。但 `ClientBase<T>` 的情况并非如此。它只会在运行时创建代理，因此它将处理所有事情。

为此，创建一个代理类，其中包括 `System.ServiceModel` 和 `MyCalculatorService` 的引用。

```csharp
using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.ServiceModel;
using MyCalculatorService;

namespace MyCalculatorServiceProxy {
   // WCF create proxy for ISimpleCalculator using ClientBase
   public class MyCalculatorServiceProxy :
   ClientBase<ISimpleCalculator>,
   ISimpleCalculator {
      public int Add(int num1, int num2) {
         //Call base to do funtion
         return base.Channel.Add(num1, num2);
      }
   }
}
```

现在，创建一个控制台应用程序，其中包括 `System.ServiceModel` 和 `MyCalculatorServiceProxy` 的引用。

```csharp
using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.ServiceModel;
using MyCalculatorServiceProxy;

namespace MyCalculatorServiceClient {
   class Program {
      static void Main(string[] args) {
         MyCalculatorServiceProxy.MyCalculatorServiceProxy proxy =
            new MyCalculatorServiceProxy.MyCalculatorServiceProxy();

         Console.WriteLine("Client is running at " + DateTime.Now.ToString());
         Console.WriteLine("Sum of two numbers. 5 + 5 =" + proxy.Add(5,5));
         Console.ReadLine();
      }
   }
}
```

### 步骤 2 - 配置端点

应将端点（与服务相同）信息添加到客户端应用程序的配置文件中。

```xml
<?xml version = "1.0" encoding = "utf-8" ?>
<configuration>
   <system.serviceModel>
      <client>
         <endpoint address
            ="http://localhost:8090/MyCalculatorServiceProxy/ISimpleCalculator"
            binding = "wsHttpBinding" contract
            ="MyCalculatorServiceProxy.ISimpleCalculator">
         </endpoint>
      </client>
   </system.serviceModel>
</configuration>
```

### 步骤 3 - 运行客户端

在运行客户端应用程序之前，您需要运行服务。下面显示的是客户端应用程序的输出。

![Wcf 消费服务自我 3](img/366ad705a61801b6b6a5f87d30a9ee93.png)

## 使用 WAS 中托管的 WCF 服务

使用 WAS 中托管的 WCF 服务是一个简单的过程，仅涉及几个步骤。步骤如下：

*   将代理类和配置文件添加到客户端应用程序。
*   为 `MathServiceClient` 创建对象并调用该方法。

```csharp
using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;

namespace WASHostedClient {
   class Program {
      static void Main(string[] args) {
         MathServiceClient client = new MathServiceClient();
         Console.WriteLine("Sum of two number 5,6");
         Console.WriteLine(client.Add(5, 6));
         Console.ReadLine();
      }
   }
}
```

输出如下所示。

![Wcf 消费服务 WAS 2](img/bb907a843293b0c1ee42035e1178ce3e.png)

## 使用 Windows 服务中托管的 WCF 服务

下面通过编码和说明详细描述了如何使用 Windows 服务中托管的 WCF 服务的分步过程。

一旦成功托管，我们就可以为该服务创建一个代理类并开始在客户端应用程序中使用。此处显示的是 IIS 托管类型消耗。

![Wcf 消费服务 Windows 服务 1](img/df4825646b28384c52dfce29e4513cfc.png)

添加 `ServiceModel` 的引用。

```csharp
using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;

namespace WindowServiceClient {
   class Program {
      static void Main(string[] args) {
         //Creating Proxy for the MyService
         MyServiceClient client = new MyServiceClient();
         Console.WriteLine("Client calling the service...");
         Console.WriteLine("Sum of two numbers 5,6");
         Console.WriteLine(client.Add(5, 6));

         Console.WriteLine("Subtraction of two numbers 6,5");
         Console.WriteLine(client.Sub(6, 5));

         Console.WriteLine("Multiplication of two numbers 6,5");
         Console.WriteLine(client.Mul(6, 5));

         Console.WriteLine("Division of two numbers 6,3");
         Console.WriteLine(client.Div(6, 3));
         Console.Read();
      }
   }
}
```

输出如下：

![Wcf 消费服务 Windows 服务 3](img/17cb4984af6d571a5a5f43815696504d.png)