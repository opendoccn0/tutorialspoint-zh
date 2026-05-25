# Jenkins - 代码分析

* * *

Jenkins 有许多代码分析插件。各种插件可以在[https://wiki.jenkins-ci.org/display/JENKINS/Static+Code+Analysis+Plugins找到](https://wiki.jenkins-ci.org/display/JENKINS/Static+Code+Analysis+Plug-ins)

![Jenkins代码分析](img/6b0fe3b851b99f6335a9c90d8cca0915.png)

该插件提供静态代码分析插件的实用程序。Jenkins可以解析各种代码分析工具（例如CheckStyle、FindBugs、PMD等）的结果文件。对于每个相应的代码分析工具，都需要在Jenkins中安装一个插件。

此外，还可以使用附加插件[静态分析收集器，它将这些插件的各个结果组合到单个趋势图和视图中。](https://wiki.jenkins-ci.org/display/JENKINS/Analysis+Collector+Plugin)

这些插件可以提供诸如

*   作业中的警告总数
*   显示构建的新警告和固定警告
*   显示每个构建的警告数量的趋势报告
*   按模块、包、类别或类型找到的警告概述
*   所发现警告的详细报告，可选择按严重性（或新的和已修复的）进行过滤