# Angular 8 - 安装

* * *

本章介绍如何在计算机上安装**Angular 8 。**在进行安装之前，我们首先验证先决条件。

### 先决条件

我们已经知道，Angular 是用**TypeScript**编写的。我们需要**Node**和**npm**将文件编译成**JavaScript**之后，我们就可以部署我们的应用程序。为此，必须在系统中安装**Node.js。**希望您已经在计算机上安装了**Node.js。**

我们可以使用以下命令检查它 -

```
node --version

```

可以看到node的版本。如下所示 -

```
v14.2.0

```

如果未安装**Node**，您可以通过访问以下链接下载并安装 -

[https://nodejs.org/en/download/。](https://nodejs.org/en/download/.)

## 角度8安装

Angular 8 CLI 安装基于非常简单的步骤。安装过程不会超过五分钟。

**npm**用于安装**Angular 8** CLI。安装**Node.js**后， **npm**也会安装。如果您想验证它，请输入以下命令

```
npm -v

```

您可以看到下面的版本 -

```
6.14.4

```

让我们使用**npm安装****Angular 8** CLI，如下所示 -

 **```
npm install -g @angular/cli@^8.0.0

```

要验证**Angular 8**是否已正确安装在您的计算机上，请输入以下命令 -

```
ng version

```

您可以看到以下响应 -

```
Angular CLI: 8.3.26 
Node: 14.2.0 
OS: win32 x64 
Angular: ... 
Package                    Version 
------------------------------------------------------
@angular-devkit/architect  0.803.26 
@angular-devkit/core       8.3.26 
@angular-devkit/schematics 8.3.26 
@schematics/angular        8.3.26 
@schematics/update         0.803.26 
rxjs                       6.4.0

```**