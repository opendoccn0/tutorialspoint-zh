# 讨论动物园管理员

* * *

ZooKeeper 是一种分布式协调服务，用于管理大量主机。在分布式环境中协调和管理服务是一个复杂的过程。ZooKeeper 以其简单的架构和 API 解决了这个问题。ZooKeeper 允许开发人员专注于核心应用程序逻辑，而无需担心应用程序的分布式特性。

ZooKeeper 框架最初是在“Yahoo!”构建的。以简单而可靠的方式访问他们的应用程序。后来，Apache ZooKeeper 成为 Hadoop、HBase 和其他分布式框架使用的有组织服务的标准。例如，Apache HBase 使用 ZooKeeper 来跟踪分布式数据的状态。本教程介绍了 ZooKeeper 的基础知识、如何在分布式环境中安装和部署 ZooKeeper 集群，最后以一些使用 Java 编程的示例和示例应用程序作为结束语。

 [https://www.facebook.com/v2.3/plugins/comments.php?app_id=471319149685276&channel=https%3A%2F%2Fstaticxx.facebook.com%2Fx%2Fconnect%2Fxd_arbiter%2F%3Fversion%3D46%23cb%3Df271af679d0bea4%26domain%3D127.0.0.1%26is_canvas%3Dfalse%26origin%3Dhttp%253A%252F%252F127.0.0.1%252Ff35db4b994e63d4%26relation%3Dparent.parent&color_scheme=light&container_width=1286&height=100&href=http%3A%2F%2Fwww.tutorialspoint.com%2Fzookeeper%2Fzookeeper_discussion.htm&locale=en_US&numposts=5&sdk=joey&version=v2.3&width=](https://www.facebook.com/v2.3/plugins/comments.php?app_id=471319149685276&channel=https%3A%2F%2Fstaticxx.facebook.com%2Fx%2Fconnect%2Fxd_arbiter%2F%3Fversion%3D46%23cb%3Df271af679d0bea4%26domain%3D127.0.0.1%26is_canvas%3Dfalse%26origin%3Dhttp%253A%252F%252F127.0.0.1%252Ff35db4b994e63d4%26relation%3Dparent.parent&color_scheme=light&container_width=1286&height=100&href=http%3A%2F%2Fwww.tutorialspoint.com%2Fzookeeper%2Fzookeeper_discussion.htm&locale=en_US&numposts=5&sdk=joey&version=v2.3&width=)