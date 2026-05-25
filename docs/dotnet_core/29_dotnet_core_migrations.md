# .NET Core - 迁移

* * *

在本章中，我们将迁移包含**project.json**文件构建系统而不是**MSBuild (*.csproj) 的**控制台应用程序。因此，我们有一个旧项目，其中包含以下文件。

![以下文件](img/3cb5d7970ec66f9252e20336e55199a8.png)

现在的问题是，为什么我们需要迁移？该项目是使用 .NET Core 1.0 预览版 2 工具创建的，现在我们已经安装了 .NET Core 2.0 预览版 1 工具。现在，当您使用 .NET Core 2.0 命令行实用程序构建此应用程序时，您将看到以下错误。

![跟随误差](img/428c9a676440c4b9b472e06db81a583c.png)

这是因为**project.json**构建系统在.NET Core 2.0中不再可用，因此我们需要迁移才能使其正常工作。要查看可用的命令，让我们运行以下命令。

```
dotnet help 

```

在命令部分中，您可以看到不同的命令，还可以看到**migrate**命令，该命令会将基于 project.json 的项目迁移到基于 MSBuild 的项目。

![迁移](img/dccc637c0bc790d3ca3bf108c7cef611.png)

现在让我们运行以下命令。

```
dotnet migrate 

```

您将看到迁移过程的摘要，在这里您还可以看到项目已成功迁移。

![迁移成功](img/9d46059ba4d3781796f1c106390ed428.png)

现在让我们使用以下命令查看目录结构。

```
tree /f 

```

现在，您将在项目根目录中看到 *.csproj 文件以及 Program.cs 文件，并且 project.json 已移动到备份文件夹。

![备份文件夹](img/177a59a973d1d2cf0d0ef20c11a631bf.png)

让我们打开**console.csproj**文件。现在，您可以通过运行以下命令使用 MSBuild 系统恢复和构建该项目。

```
dotnet restore 

```

您现在可以看到所有包都已恢复。

![点网恢复](img/2aeac14924a0eacccc0b3c1bad112a91.png)

您现在可以使用以下命令构建项目。

```
dotnet build 

```

您现在可以看到使用 MSBuild 成功构建了项目，并且还在**..\bin\Debug\netcoreapp1.0**文件夹中生成了 console.dll。

![微软构建](img/ca9387a8a6512c8c7b42108686b70062.png)

以下屏幕截图显示了目录结构和文件。

![截屏](img/e4dea328a316e485562e9ab038d576ec.png)