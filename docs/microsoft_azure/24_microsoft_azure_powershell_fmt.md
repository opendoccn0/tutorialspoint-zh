# 微软Azure-PowerShell

PowerShell 是一个框架，或者可以说是由 Azure 团队构建的界面，可让用户自动化和管理 Windows Azure 服务。它是一个命令行工具，使用脚本或 `cmdlet` 来执行创建和管理存储帐户或虚拟机等任务，这些任务可以使用预设命令轻松完成。

## 安装 Azure PowerShell

**步骤 1** - 登录 Azure 管理门户。

**步骤 2** - 单击“下载”。

![安装PowerShell](img/8cfc6f9abb9af78e8b85803ecc9d7f49.png)

**步骤 3** - 在以下屏幕中，找到“命令行工具”，然后找到“Windows Azure PowerShell”。单击其下方列出的“安装”以下载安装程序并进行安装。

![命令行工具](img/c3b14c7c4b30d8bd9e6c9f440f260991.png)

或者，您可以访问链接[http://www.windowsazure.com/en-us/manage/downloads/](http://www.windowsazure.com/en-us/manage/downloads/)

## 连接到您的订阅

安装 Azure PowerShell 后，您必须将其连接到您的 Azure 订阅。

**步骤 1** - 在程序中找到 Microsoft“Azure PowerShell”。

![Azure PowerShell](img/6daeacfac2572261a58ff7ccd3e2236c.png)

**步骤 2** - 将其固定到任务栏。您可以通过将其固定到 Windows 8 中的任务栏来将其作为 `ISE` 运行。不知何故，如果它没有显示“以管理员身份运行 `ISE`”选项，则它是在程序中。`ISE` 可以轻松复制粘贴命令。

**步骤 3** - 右键单击​​“Microsoft Azure PowerShell”并选择“以管理员身份运行 `ISE`”。

![ISE 管理员](img/3e00fe88293e600426671543a50b77d7.png)

## 连接到您的 Azure 帐户

### 使用活动目录

要开始使用 Azure 任务，您必须首先将 Azure 帐户添加到 PowerShell。您只需在计算机上执行一次此步骤，每次运行 Azure PowerShell 时，它都会自动连接到该帐户。

**步骤 1** - 在 PowerShell 中输入以下 `cmdlet`。

```
Add-AzureAccount
```

**步骤 2** - 将弹出下图所示的屏幕，并要求您提供帐户凭据。输入凭据并登录。

![活动目录](img/e0f8e595afd897235d77b89d33818177.png)

**步骤 3** - 现在您已准备好使用 Azure PowerShell 在 Azure 中执行任务。

### 使用证书

在此方法中，您可以在您的计算机上下载证书并使用该证书登录我们的帐户。

**步骤 1** - 在 PowerShell 中输入以下 `cmdlet`。系统将提示您保存文件，并且该文件将以扩展名下载到您的计算机上。*发布设置*。

```
Get-AzurePublishSettingsFile
```

您将在计算机上看到类似的文件。

![证书](img/d9e33ab015216f70e8bcdef47b71a1bd.png)

**步骤 2** - 输入以下 `cmdlet`。突出显示的部分是上一步下载的文件的路径。还将文件名替换为您的文件名

```
Import-AzurePublishSettingsFile C:\Users\Sahil\Downloads\BizSpark-11-5-2015credentials.publishsettings
```

![PowerShell ISE](img/3a3b3649cf981d0a9388c684fc81436d.png)

**步骤 3** - 只是为了确保一切顺利。运行以下 `cmdlet`。它将显示您的帐户和订阅的详细信息。

```
Get-AzureAccount
Get-AzureSubscription
```

您可以向 Azure PowerShell 添加多个帐户。

## 删除 Azure 帐户

运行以下 `cmdlet`。将突出显示的部分替换为您的帐户 `ID`。它会要求您确认，然后就完成了。

```
Remove-AzureAccount -Name myaccount@somesite.example
```

![删除 Azure 帐户](img/42df9ecdce58b701f09cfd74405031db.png)

## 得到帮助

以下 `cmdlet` 将列出可用于 Azure 任务的所有命令。

```
Get-Help Azure
```

有很多任务可以使用 PowerShell 进行管理，例如创建和管理 Web 应用程序、存储帐户、虚拟机等。事实上，许多用户发现与 Azure 管理门户相比，PowerShell 更快、更好。要使用 PowerShell 管理 Azure 存储，请参阅本教程中的表、Blob 和队列章节。