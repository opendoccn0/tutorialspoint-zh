# 使用 MSBuild 恢复和构建

* * *

在本章中，我们将讨论如何使用命令行实用程序恢复和构建 MSBuild (*.csproj) 文件。要查看 .NET Core 2.0 预览版 1 中可用的命令，让我们运行以下命令。

```
dotnet help 

```

您将看到所有命令，例如新建、恢复、构建等。

![恢复](img/d0604163190cd1a612a0a3aa9a2d5224.png)

**以下是Program.cs**文件中的默认实现。

```
using System;  
namespace MSBuild { 
   class Program { 
      static void Main(string[] args) { 
         Console.WriteLine("Hello World!"); 
      } 
   } 
} 

```

现在让我们执行以下命令来查看进度。

```
dotnet build

```

你会看到很多错误。这些错误需要纠正。

![很多错误](img/4f67c04e60f028988e39593a986314a3.png)

现在让我们运行以下命令。

```
dotnet restore

```

可以看到所有的包都恢复了。还生成了一些新的文件夹和文件。

![生成](img/6493fb5d8f0c1dfe701722460ef72a08.png)

要查看目录结构，让我们运行以下命令。

```
tree /f 

```

以下是目录结构 -

![目录结构](img/9daeb9abb50e5901bdf94dc187401661.png)

现在让我们再次运行以下命令来重建项目。

```
dotnet build

```

现在您的项目将成功构建，没有任何错误，并且 MSBuild.dll 也已创建。

![MSBuild.dll](img/29117ec1d0a0fd1c3b6c792fa27a92c2.png)

要查看输出，让我们运行以下命令 -

```
dotnet run 

```

您可以在控制台上看到以下输出。

![控制台输出](img/67d06f5bdfec01a35835ce6a1a28941d.png)