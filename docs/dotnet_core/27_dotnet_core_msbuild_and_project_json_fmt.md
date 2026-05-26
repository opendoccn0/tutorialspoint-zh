# .NET Core - MSBuild 和 project.json

.NET Core 决定放弃 `project.json` 并返回到 MSBuild 和 `*.csproj`。这是刚刚发布的 .Net Core 2.0 Preview1 工具中已经发生的事情。这相当令人失望，因为 `project.json` 让人耳目一新。然而，这是可以理解的，并且也有很多优点。

现在让我们讨论这一变化带来的优势：

*   这将使现有 Visual Studio 解决方案向 .NET Core 的过渡变得简单。
*   这是一个巨大的变化，它还将能够利用基于 MSBuild 的 CI/RM 的现有投资。
*   在 MSBuild 构建过程中，我们可以想到增量编译、解决构建时依赖、配置管理等。
*   要按时发布 `dotnet cli` 需要做大量工作，因为它不再仅仅涉及 ASP.NET Core，还涉及控制台应用程序、UWP 应用程序等。

以下是 MSBuild 和 `*.csproj` 中的更改：

*   `project.json` 文件 (`*.xproj`) 将替换为 MSBuild (`*.csproj`)。
*   `project.json` 中的功能将开始合并回 `*.csproj`。
*   目前尚不清楚他们将如何处理包列表，但有人提到他们可能会将其保留为 `nuget.json` 下的 JSON 或将其合并到 `*.csproj` 中。
*   据说，如果使用 Visual Studio，过渡应该是平滑的并且可能是自动的。

## MSBuild 的优点

*   MSBuild 是开源的，可在 GitHub 上获取，并且必将成为完全跨平台的。
*   MSBuild 将极大地简化和修剪 `*.csproj` 的结构。
*   Microsoft 还推出了一个新的项目系统，该系统将在不需要 Visual Studio 的情况下启用许多场景，详细信息请参见此 URL [https://github.com/dotnet/roslyn-project-system/](https://github.com/dotnet/roslyn-project-system/)。
*   目标是，即使使用 MSBuild 设置，在 Visual Studio IDE 中处理构建和项目也将与在其外部一样无缝。

## MSBuild 与 project.json

现在，让我们通过执行以下命令，使用 .NET Core Preview2 工具创建一个新的控制台项目。

```
dotnet new -t console
```

要查看此项目中创建的所有文件，请运行 `dir` 命令。

![运行目录](img/64d198967f461eb24857e10fb7180aa2.png)

您可以看到创建了两个文件：`Program.cs` 和 `project.json` 文件。

现在，让我们通过执行以下命令，使用 .NET Core 2 Preview1 工具创建一个控制台应用程序。

```
dotnet new console
```

要查看此项目中创建的所有文件，请运行 `dir` 命令。您可以看到创建了三个文件：`Program.cs`、`NuGet.config` 和 `MSBuild.csproj`，而不是 `project.json` 文件。

![安慰](img/b28992a81f2355b4ca32d83716dd30b1.png)

现在让我们并排比较 `project.json` 和 `MSBuild.csproj` 文件。

![比较](img/8beda23858c577181c09d0aa1c50a94a.png)

左边是 JSON 格式的文件，右边是 XML 格式的文件。您可以看到在 `project.json` 文件的 `dependency` 部分中，有 `netcoreapp1.0`，而在 `MSBuild.csproj` 文件中，您将看到 `netcoreapp2.0`。