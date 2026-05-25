# Apache NiFi - 配置

Apache NiFi 是高度可配置的平台。`conf`目录下的`nifi.properties`文件包含大部分配置。

Apache NiFi 的常用属性如下 -

## 核心属性

本节包含运行 NiFi 实例所必需的属性。

| 编号 | 物业名称 | 默认值 | 描述 |
| --- | --- | --- | --- |
| 1 | `nifi.flow.configuration.file` | `./conf/flow.xml.gz` | 此属性包含`flow.xml`文件的路径。该文件包含 NiFi 中创建的所有数据流。 |
| 2 | `nifi.flow.configuration.archive.enabled` | `true` | 该属性用于启用或禁用 NiFi 中的存档。 |
| 3 | `nifi.flow.configuration.archive.dir` | `./conf/archive/` | 该属性用于指定存档目录。 |
| 4 | `nifi.flow.configuration.archive.max.time` | `30 days` | 这用于指定归档内容的保留时间。 |
| 5 | `nifi.flow.configuration.archive.max.storage` | `500 MB` | 它包含归档目录可以增长的最大大小。 |
| 6 | `nifi.authorizer.configuration.file` | `./conf/authorizers.xml` | 指定授权者配置文件，用于用户授权。 |
| 7 | `nifi.login.identity.provider.configuration.file` | `./conf/login-identity-providers.xml` | 该属性包含登录身份提供者的配置。 |
| 8 | `nifi.templates.directory` | `./conf/templates` | 该属性用于指定存储 NiFi 模板的目录。 |
| 9 | `nifi.nar.library.directory` | `./lib` | 此属性包含库的路径，NiFi 将使用该路径使用此`lib`文件夹中存在的 NAR 文件加载所有组件。 |
| 10 | `nifi.nar.working.directory` | `./work/nar/` | 一旦 NiFi 处理完解压后的 nar 文件，该目录将存储它们。 |
| 11 | `nifi.documentation.working.directory` | `./work/documentation/components` | 该目录包含所有组件的文档。 |

## 状态管理

这些属性用于存储有助于启动处理的组件的状态，其中组件在重新启动后离开并在下一个计划运行中。

| 编号 | 物业名称 | 默认值 | 描述 |
| --- | --- | --- | --- |
| 1 | `nifi.state.management.configuration.file` | `./conf/state-management.xml` | 此属性包含`state-management.xml`文件的路径。该文件包含该 NiFi 实例的数据流中存在的所有组件状态。 |
| 2 | `nifi.state.management.provider.local` | `local-provider` | 它包含本地状态提供商的 ID。 |
| 3 | `nifi.state.management.provider.cluster` | `zk-provider` | 此属性包含集群范围内的状态提供程序的 ID。如果 NiFi 未集群，则该值将被忽略，但如果在集群中运行则必须填充。 |
| 4 | `nifi.state.management.embedded.zookeeper.start` | `false` | 此属性指定 NiFi 的此实例是否应运行嵌入式 ZooKeeper 服务器。 |
| 5 | `nifi.state.management.embedded.zookeeper.properties` | `./conf/zookeeper.properties` | 此属性包含提供在`<nifi.state.management.embedded.zookeeper.start>`设置为`true`时使用的 ZooKeeper 属性的属性文件的路径。 |

## 流文件存储库

现在让我们看看 FlowFile 存储库的重要细节 -

| 编号 | 物业名称 | 默认值 | 描述 |
| --- | --- | --- | --- |
| 1 | `nifi.flowfile.repository.implementation` | `org.apache.nifi.controller.repository.WriteAheadFlowFileRepository` | 此属性用于指定将流文件存储在内存还是磁盘中。如果用户想要将流文件存储在内存中，则更改为`org.apache.nifi.controller.repository.VolatileFlowFileRepository`。 |
| 2 | `nifi.flowfile.repository.directory` | `./flowfile_repository` | 指定流程文件存储库的目录。 |