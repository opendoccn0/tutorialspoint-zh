# .NET Core - 入门

* * *

Visual Studio 2015 为开发 .NET Core 应用程序提供了功能齐全的开发环境。在本章中，我们将在 Visual Studio 中创建一个新项目。安装 Visual Studio 2015 工具后，您就可以开始构建新的 .NET Core 应用程序。

![核心应用](img/bcf5ba16b5f67df2792192dd18e214b9.png)

在**“新建项目”**对话框的“模板”列表中，展开“Visual C#”节点并选择“.NET Core”，您应该会看到以下三个新项目模板

*   类库（.NET Core）
*   控制台应用程序（.NET Core）
*   ASP.NET Core Web 应用程序（.NET Core）

在“新建项目”对话框的中间窗格中，选择“控制台应用程序 (.NET Core)”并将其命名为“FirstApp”，然后单击“确定”。

![第一个应用程序](img/505efbc2173d7d12e079d2ba7c7cd0e9.png)

Visual Studio 将打开新创建的项目，您将在“解决方案资源管理器”窗口中看到该项目中的所有文件。

为了测试 .NET Core 控制台应用程序是否正常工作，我们添加以下行。

```
using System; 
using System.Collections.Generic; 
using System.Linq; 
using System.Threading.Tasks; 

namespace FirstApp { 
   public class Program { 
      public static void Main(string[] args) { 
         Console.WriteLine("Hello guys, welcome to .NET Core world!"); 
      } 
   } 
}

```

现在，运行该应用程序。您应该看到以下输出。

![输出](img/35760914961e7fac13d502bbc800e427.png)