# WCF-自托管

---

此处，WCF 服务托管在控制台应用程序中。下面给出的是按顺序排列的适当步骤的过程，解释了整个过程。

**步骤 1** - 首先，让我们创建服务合约及其实现。创建一个控制台应用程序并将其命名为`MyCalculatorService`。这是一个返回两个数字相加的简单服务。

![Wcf 托管服务自我 1](img/7a0d242520ffe67b4b8bd14a3daf9c08.png)

**步骤 2** - 现在，右键单击解决方案资源管理器中的引用，然后单击添加引用。将打开以下窗口；将`System.ServiceModel`引用添加到项目中。

![Wcf 托管服务自我 2](img/09d1075f55f60b510aafdc0d0172a0d4.png)

**步骤 3** - 创建`ISimpleCalculator`接口，将`ServiceContract`和`OperationContract`属性添加到类和函数中，如下所示。您将在后面的课程中了解更多有关这些合同的信息。这些合约将向外界公开使用该服务的方法。

**步骤 4** - 该文件背后的代码如下 -

```csharp
using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.ServiceModel;

namespace MyCalculatorWCFService {
   [ServiceContract()]
   Public interface ISimpleCalculator {
      [OperationContract()]
      int Add(int num1, int num2);
   }
}
```

**步骤 5** - `SimpleCalculator`是`ISimpleCalculator`接口的实现类，如下所示。

```csharp
using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;

namespace MyCalculatorWCFService {
   Class SimpleCalculator : ISimpleCalculator {
      Public int Add(int num1, int num2) {
         return num1 + num2;
      }
   }
}
```

**步骤 6** - 现在，我们已准备好服务。让我们开始实施托管流程。创建一个新的控制台应用程序并将其命名为“MyCalculatorWCFServiceHost”。

![Wcf 托管服务自我 5](img/64cb76161d8e476de7ff7322296c9b0d.png)

**步骤 7** - 添加`system.servicemodel`和项目`MyCalculatorWCFService`的引用。

![Wcf 托管服务 6](img/3a4d0d1aca7d05db31b6a037f5b35525.png)

其背后的代码如下 -

```csharp
using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using MyCalculatorWCFService;
using System.ServiceModel;
using System.ServiceModel.Description;

namespace MyCalculatorWCFServiceHost {
   class Program {
      static void Main(string[] args) {
         //Create a URI to serve as the base address
         Uri httpUrl = new Uri("http://localhost:8090/MyCalculatorWCFService/SimpleCalculator");

         //Create ServiceHost
         ServiceHost host = new ServiceHost(typeof(MyCalculatorWCFService.ISimpleCalculator), httpUrl);

         //Add a service endpoint
         host.AddServiceEndpoint(typeof(MyCalculatorWCFService.ISimpleCalculator), new WSHttpBinding(), "");

         //Enable metadata exchange
         ServiceMetadataBehavior smb = new ServiceMetadataBehavior();
         smb.HttpGetEnabled = true;
         host.Description.Behaviors.Add(smb);

         //Start the Service
         host.Open();
         Console.WriteLine("Service is host at " + DateTime.Now.ToString());
         Console.WriteLine("Host is running... Press  key to stop");
         Console.ReadLine();
      }
   }
}
```

![Wcf 托管服务自我 8](img/6716d1472bdef9d30b2afcc1ff0b6319.png)