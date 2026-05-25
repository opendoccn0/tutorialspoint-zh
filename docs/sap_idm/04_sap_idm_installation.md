# SAP IDM - 安装

* * *

您可以在分布式环境中安装 SAP IdM 系统，其中每个进程在单独的系统上运行。您可以使用任何操作系统来执行安装并选择任何数据库，如 MS SQL、Oracle、DB2 等。

您可以使用软件配置管理器 (SWPM) 工具来执行 IdM 的安装。通过执行以下步骤，您可以安装 SAP IdM -

## 安装 IdM 核心组件

要安装 IdM 核心组件，请使用 OD 管理员帐户和 stat Software Provisioning 管理器工具 (sapinst.exe) 登录，然后选择 SAP Identity Management 8.0 $\rightarrow$ Installation $\rightarrow$ Distributed System $\rightarrow$ SAP Identity Management Core Component 作为如下所示

![SAP 身份管理核心组件](img/03d15b903851b9302e13012c8fbf4d36.png)

在典型模式下运行安装。开始核心组件安装后，您需要传递 SAP SID 和目标驱动器。

![以典型模式运行安装](img/2aecc0ffa847bfcd79bdb45f37c907c8.png)

按照安装步骤操作并传递 SAP 存档、SAP 主机代理等的路径。接下来，系统将提示您选择数据库系统 -

![选择数据库系统](img/d07776f41ae86d6b8eccb38b4174853d.png)

提供数据库运行所在的主机名、端口号和 IdM 数据库的凭据 -

![身份管理数据库](img/37835bc887549284c5c4a255795f0d30.png)

在下一个窗口中，您必须提供用于 IdM 包的数据库架构前缀和基本限定名称 -

![IdM 包](img/52f24350bb7fd79a288bd73aaf580f05.png)

在后续步骤中传递其他参数并按照说明步骤操作，然后单击“下一步”按钮运行安装。当 IdM 核心组件安装完成时，将出现以下消息 -

![运行安装](img/5ca53cc0c897637e5f876240f47a47fc.png)

## 安装 SAP IdM 运行时和其他开发人员组件

登录到要安装 IdM 运行时和其他可部署组件的其他主机，打开 Software Provisioning Manager 并选择 SAP Identity Management 8.0 $\rightarrow$ 安装 $\rightarrow$ 分布式系统 $\rightarrow$ SAP Identity Management 调度程序实例。

![SAP Identity Management 调度程序实例](img/261becf6dd0f5754a2ce866264c5c967.png)

以典型模式启动安装过程并提供 SAP IdM 系统的配置文件 ddir 补丁，如下所示 -

![SAP IdM 系统](img/0be9301eb6cf39f7268053933bcb6d04.png)

按照安装步骤进行操作，并将分配给 SAP IdM 调度程序的实例编号传递给 SAP IdM 调度程序，或者您也可以使用默认值。

![SAP IdM 调度程序](img/71757061e5128764be599b93e486da18.png)

在下一步中，提供驱动程序路径和 JDBC 驱动程序类名。检查参数并继续完成安装步骤。

![完成安装步骤](img/3ae1d76c31080f465437ca7e89783b59.png)

## 安装 SAP IdM 可部署组件

打开软件配置管理器。选择 SAP Identity Management 8.0 $\rightarrow$ 安装 $\rightarrow$ 分布式系统 $\rightarrow$ SAP NetWeaver AS Java 上的 SAP Identity Management 组件。

![SAP NetWeaver AS Java](img/36a921c8536264942132d1920e10f638.png)

这将安装以下组件 -

### 强制组件

*   SAP IdM Developer Studio 服务

*   SAP IdM 用户界面

### 附加组件

*   SAP IdM REST 接口

*   SAP IdM 门户内容

*   身份联合

按照之前安装中的步骤进行操作，并提供要使用这些组件的 NetWeaver Java 系统的 SAP SID -

![NetWeaver Java 系统的 SAP SID](img/60b10361e8f9ae4f5a15618f05220aa1.png)

在下一步中，您需要选择要部署的其他 IdM 可部署组件 -

![IdM 可部署组件](img/7b7947e71f651b23d8557dbab91c8ec4.png)

选择其他组件后，单击“下一步”按钮，SAP IdM 可部署组件的安装将完成。

![附加组件](img/ed60a17d01a7de0dcc5de5ae723dd1ff.png)

## 虚拟安装 Active Directory 服务器

打开 Software Provisioning Manager 并选择 SAP Identity Management 8.0 $\rightarrow$ 安装 $\rightarrow$ 其他组件 $\rightarrow$ SAP Identity Management 虚拟目录服务器。这将在选定的主机上安装虚拟目录服务器实例 8.0。

![虚拟安装 Active Directory 服务器](img/bfe1cd03c23beaabe7d93e7b2c28cb8e.png)

按照安装步骤操作并提供实例编号以分配给虚拟目录服务器，或者您可以使用提供的默认值。

![虚拟目录服务器](img/002ef13c7baa5d94e800539066579315.png)

下一步是检查参数并完成安装过程。

![安装过程](img/9d7ff819abd52e2647fa4145b397087c.png)