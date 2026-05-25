# Jenkins - 服务器维护

* * *

以下是您将执行的一些基本活动，其中一些是 Jenkins 服务器维护的最佳实践

## 网址选项

以下命令附加到 Jenkins 实例 URL 后将在 Jenkins 实例上执行相关操作。

**http://localhost:8080/jenkins/exit** - 关闭 jenkins

**http://localhost:8080/jenkins/restart** - 重新启动 jenkins

**http://localhost:8080/jenkins/reload** - 重新加载配置

## 备份 Jenkins 主页

Jenkins 主目录只不过是驱动器上 Jenkins 存储作业、构建等所有信息的位置。当您单击“管理 Jenkins”→“配置系统”时，可以看到主目录的位置。

![备份 Jenkins 主页](img/f21f23d8e661b70044fc989b97e2dd1c.png)

在具有最多可用磁盘空间的分区上设置 Jenkins – 由于 Jenkins 会获取定义的各种作业的源代码并进行连续构建，因此请始终确保 Jenkins 设置在具有足够硬盘空间的驱动器上。如果您的硬盘空间不足，那么 Jenkins 实例上的所有构建都将开始失败。

另一个最佳实践是编写可以执行清理操作的 cron 作业或维护任务，以避免安装 Jenkins 的磁盘变满。