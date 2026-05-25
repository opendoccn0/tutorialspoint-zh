# Microsoft Azure - Blob

* * *

首先我们来了解一下什么是Blob。**“Blob ”**一词扩展为**二进制**大型**对象**。Blob 包括图像、文本文件、视频和音频。Windows Azure 提供的服务中存在三种类型的 blob，即块 blob、追加 blob 和页 blob。

 ***   **块 blob**是具有唯一块 ID 的各个块的集合。块 blob 允许用户上传大量数据。

*   **追加 blob**是优化的块，有助于提高操作效率。

*   **页面 blob**是页面的编译。它们允许随机读取和写入操作。创建 blob 时，如果未指定类型，则默认情况下会将其设置为块类型。

所有 blob 都必须位于存储中的容器内。以下是如何在 Azure 存储中创建容器。

## 创建容器

**步骤 1** - 转到 Azure 门户，然后转到您的存储帐户。

**步骤 2** - 通过单击“创建新容器”来创建容器，如下图所示。

![Blob 创建容器](img/f22db6275d40f27ec6a258d03c554186.png)

访问下拉列表中有三个选项，用于设置可以访问 blob 的人员的权限。“私人”选项将只允许帐户所有者访问它。“公共容器”将允许匿名访问该容器的所有内容。“公共 blob”选项将设置对 blob 的开放访问，但不允许访问容器。

## 使用 PowerShell 上传 Blob

**步骤 1** - 转到任务栏中的“Windows PowerShell”并右键单击。选择“以管理员身份运行 ISE”。

**步骤 2** - 以下命令将允许您访问您的帐户。您必须更改所有命令中突出显示的字段。

```
$context = New-AzureStorageContext -StorageAccountName tutorialspoint StorageAccountKey

iUZNeeJD+ChFHt9XHL6D5rkKFWjzyW4FhV0iLyvweDi+Xtzfy76juPzJ+mWtDmbqCWjsu/nr+1pqBJj rdOO2+A== 

```

**步骤 3** - 运行以下命令。这将为您提供 Azure 帐户的详细信息。这将确保您的订阅已全部设置完毕。

```
Get-AzureSubscription 

```

**步骤 4** - 运行以下命令来上传文件。

```
Set-AzureStorageBlobContent -Blob Montiorlog.png -Container images -File 
"E:\MyPictures\MonitorLog.png" -Context $context -Force

```

![使用 PowerShell 上传 Blob](img/1c76c38cbf86112ce80bb6bcf45a5c02.png)

**步骤 5** - 要检查文件是否已上传，请运行以下命令。

```
Get-AzureStorageBlob -Container $ContainerName -Context $ctx | Select Name 

```

## 下载 Blob

**步骤 1** - 设置要下载文件的目录。

```
$localTargetDirectory = "C:\Users\Sahil\Downloads"

```

**第 2 步**- 下载它。

```
$BlobName = "Montiorlog.png" Get-AzureStorageBlobContent -Blob $BlobName 
Container $ContainerName -Destination $localTargetDirectory -Context $ctx

```

请记住以下几点 -

*   所有命令名和文件名都区分大小写。

*   命令应位于一行中，或者应通过在前一行中附加 ` 来在下一行中继续（` 是 PowerShell 中的连续字符）

## 使用 Azure 存储资源管理器管理 Blob

使用“Azure 存储资源管理器”界面管理 blob 非常简单，因为它就像 Windows 文件和文件夹资源管理器一样。您可以创建新容器、上传 blob、以列出的格式查看它们，然后下载它们。此外，您可以使用此界面以非常简单的方式将它们复制到辅助位置。下图让这个过程一目了然。可以看出，添加帐户后，我们可以从下拉列表中选择它并开始。它使操作 Azure 存储变得非常容易。

![管理存储资源管理器](img/4a2bcfccfba2a850889983d54092e9e5.png)**