# Microsoft Azure - 应用程序部署

* * *

在本章中，我们将讨论在 Windows Azure 上部署应用程序的不同方法。当我们说应用程序时，它可以是网络应用程序或移动应用程序。早期的网络应用程序被称为网站，但现在到处都被称为网络应用程序。我们将在“网站”一章中讨论如何从 Visual Studio 和管理门户部署应用程序。

## 从 PowerShell 部署 Web 应用程序

要开始使用 PowerShell，请参阅教程中的“PowerShell”一章。为了从 PowerShell 部署网站，您将需要部署包。您可以从网站开发人员那里获得此信息，或者如果您从事 Web 部署，您会了解如何创建部署包。在以下部分中，首先您将了解如何在 Visual Studio 中创建部署包，然后使用 PowerShell cmdlet 在 Azure 上部署该包。

## 创建部署包

**步骤 1** - 在 Visual Studio 中转到您的网站。

**步骤 2** - 右键单击​​解决方案资源管理器中的应用程序名称。选择“发布”。

![创建部署包](img/889e1ef381f0199c527c5ddfa0681b4b.png)

**步骤 3** - 通过从下拉列表中选择“新配置文件”来创建新的配置文件。输入配置文件的名称。下拉列表中可能有不同的选项，具体取决于网站之前是否从同一台计算机发布。

![新的配置文件](img/459ed62c17f253ab997a90e4d572e08f.png)

**步骤 4** - 在下一个屏幕上，在发布方法中选择“Web 部署包”。

![网络部署包](img/66f2787e7d482185f740a09b0ea9cd83.png)

**步骤 5** - 选择存储部署包的路径。输入站点名称并单击下一步。

![我的网络档案](img/8d5ad81c81ddc54dad82c27bb3f7a5e5.png)

**步骤 6** - 在下一个屏幕上，保留默认值并选择“发布”。

完成后，在您选择位置的文件夹中，您将找到一个 zip 文件，这是部署过程中所需的。

## 使用 PowerShell 在 Azure 中创建网站

**步骤 1** - 输入以下 cmdlet 以创建网站。替换突出显示的部分。该命令将创建一个免费订阅的网站。您可以在网站创建后更改订阅。

```
New-AzureWebsite -name "mydeploymentdemo" -location "East US" 

```

![创建网站 PowerShell](img/9b85bb56925c125921a20afd948dd57b.png)

如果 cmdlet 成功，您将看到如上图所示的所有信息。您可以看到网站的 URL，在本示例中为 mydeploymentdemo.azurewebsites.net。

**步骤 2** - 您可以访问 URL 以确保一切顺利。

## 使用部署包部署网站

在 Azure 中创建网站后，您只需复制网站的代码。在本地计算机中创建 zip 文件夹（部署包）。

**步骤 1** - 输入以下 cmdlet 以部署您的网站。

```
Publish-AzureWebsiteProject -name "mydeploymentdemo" -package 
"C:\Users\Sahil\Desktop\deploymentDemo\MyWebsiteOnAzure.zip" 

```

在上面的命令行开关中，给出了刚刚创建的网站的名称以及 zip 文件在计算机上的路径。

**步骤 2** - 转到您网站的 URL。您可以看到如下图所示的网站。

![创建网站网址](img/b8bc81f007303a10900974d907381474.png)