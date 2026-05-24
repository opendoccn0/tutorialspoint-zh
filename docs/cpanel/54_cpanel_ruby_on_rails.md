# cPanel - Ruby on Rails

* * *

cPanel 的这个界面允许您创建和安装 Ruby on Rails 应用程序。如果您开发了 Ruby on Rails 应用程序，则可以使用此接口将其部署到您的服务器。

要创建 Ruby on Rails 应用程序，请按照以下步骤操作 -

**步骤 1** - 单击 cPanel 主页软件部分下的 Ruby on Rails。

![Ruby导轨](img/4857b32f2ec118108180da6e4a402cd8.png)

**步骤 2** - 在 Ruby on Rails 界面中，您将找到创建 Ruby on Rails 应用程序。

![Ruby on Rails](img/d61352c35fe71624fb81f4c69796f5d9.png)

**步骤 3** - 在应用程序名称中提供应用程序的名称。

**步骤 4** - 在您的主目录中提供应用程序的路径。

**步骤 5** - 为您的应用程序选择适当的环境。如果您希望应用程序在服务器启动时自动启动，请选择“启动时加载”。

**步骤 6** - 单击“创建”以创建新的 Ruby on Rails 应用程序。

要删除 Ruby on Rails 应用程序，您可以向下滚动到当前可用的 Ruby on Rails 应用程序列表。

![Ruby应用程序](img/46ab744a50ac364d86c06d253a9d682b.png)

单击“操作”按钮中的“删除链接”以删除该应用程序。您还可以从此界面更改应用程序的首选项。

## 创建重写

Ruby on Rails 应用程序在不同的端口上运行，而不是在传入流量上运行。人们将访问端口号 80 或 443（用于 http 和 https），因此您需要将人们从运行 Ruby on Rails 应用程序的端口重定向到。要创建重写，请向下滚动 Ruby on Rails Interface 以创建重写。单击要创建重写的应用程序名称旁边的“创建重写”链接。

![创建重写](img/589dd4dfdc7581830487d00beb0a3dfa.png)

它将带您进入以下界面。

![创建网址](img/9034b80a42b552d08a15492e903ff45e.png)

从下拉列表中选择一个域，如果需要，您也可以在 URL 文本框中为其指定一个 URL。

单击“保存”以创建重写。