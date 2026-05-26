# .NET Core - 创建测试项目

在本章中，我们将讨论如何使用`.NET Core`创建测试项目。单元测试是软件的开发过程，该软件具有应用程序的最小可测试部分（称为单元）。他们都接受单独、独立的审查，以确保其操作正确。单元测试可以自动完成，也可以手动完成。

## 打开新建项目对话框

现在让我们打开“新建项目”对话框并选择`Visual C# → .NET Core`模板。

![视觉C#](img/0bc05d28e8491d5d3af3565dc528c75e.png)

在此对话框中，您可以看到没有用于单元测试的项目模板。要创建单元测试项目，我们应该使用命令行实用程序。

## 创建测试项目

让我们转到我们创建的解决方案文件夹；创建一个测试文件夹，并在测试文件夹内创建另一个文件夹并将其命名为`StringLibraryTests`。

![字符串库测试](img/d240c27d2a460ecf363740337f717941.png)

现在让我们使用`dotnet`命令行实用程序通过执行以下命令来创建一个新的测试项目：

```
dotnet new -t xunittest
```

## 查看项目文件

现在你可以看到一个新的C#项目被创建了；让我们通过执行`dir`命令来查看该文件夹，您将看到`project.json`和`Tests.cs`文件，如下所示。

![方向命令](img/6ecde162df424421ffe9c1d967afb601.png)

这是`project.json`文件中的代码。

```
{ 
   "version": "1.0.0-*", 
   "buildOptions": { 
      "debugType": "portable" 
   }, 
   "dependencies": { 
      "System.Runtime.Serialization.Primitives": "4.1.1", 
      "xunit": "2.1.0", 
      "dotnet-test-xunit": "1.0.0-rc2-192208-24" 
   }, 
   "testRunner": "xunit", 
   "frameworks": { 
      "netcoreapp1.0": { 
         "dependencies": { 
            "Microsoft.NETCore.App": { 
               "type": "platform", 
               "version": "1.0.1" 
            } 
         }, 
         "imports": [ 
            "dotnet5.4", 
            "portable-net451+win8" 
         ] 
      } 
   } 
}
```

以下是`Tests.cs`文件中的代码。

```
using System; 
using Xunit; 
namespace Tests { 
   public class Tests { 
      [Fact] 
      public void Test1() { 
         Assert.True(true); 
      } 
   } 
}
```

## 运行测试

要从`NuGet`获取必要的依赖项，让我们执行以下命令：

```
dotnet restore
```

当必要的依赖关系恢复后，我们就可以运行测试了。

![已恢复](img/ab357cb19cdbac922956c000caac2bcb.png)

可以看到编译成功；当您向下时，您可以看到有关所执行测试的一些信息。

![已执行测试](img/936dc063625a8fbab4427a69ba8c1879.png)

目前我们执行了 1 个测试，0 个错误，0 个失败，0 个跳过，执行过程所花费的时间也作为信息提及。