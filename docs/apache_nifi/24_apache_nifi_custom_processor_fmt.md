# Apache NiFi - 定制处理器

Apache NiFi 是一个开源平台，为开发人员提供了在 NiFi 库中添加自定义处理器的选项。请按照以下步骤创建自定义处理器。

## 准备工作

*   从下面给出的链接下载 Maven 最新版本。
    [https://maven.apache.org/download.cgi](https://maven.apache.org/download.cgi)
*   添加名为 `M2_HOME` 的环境变量，并将值设置为 maven 的安装目录。
*   从下面的链接下载 Eclipse IDE。
    [https://www.eclipse.org/downloads/download.php](https://www.eclipse.org/downloads/download.php)

## 创建项目

*   打开命令提示符并执行 Maven Archetype 命令。
    ```
    > mvn archetype:generate
    ```
*   在原型项目中搜索 `nifi` 类型。
*   选择 `org.apache.nifi:nifi-processor-bundle-archetype` 项目。
*   然后从版本列表中选择本教程的最新版本，即 `1.7.1`。
*   输入 `groupId`、`artifactId`、`version`、`package`、`artifactBaseName` 等。
*   然后将创建一个具有目录的 Maven 项目。
    *   `nifi-<artifactBaseName>-processors`
    *   `nifi-<artifactBaseName>-nar`

## 导入与开发

*   在 `nifi-<artifactBaseName>-processors` 目录中运行以下命令，将项目添加到 eclipse 中。
    ```
    mvn install eclipse:eclipse
    ```
*   打开 eclipse 并从文件菜单中选择导入。
*   然后选择“现有项目到工作区”并从 eclipse 中的 `nifi-<artifactBaseName>-processors` 目录添加项目。
*   将代码添加到 `public void onTrigger(ProcessContext context, ProcessSession session)` 函数中，该函数在计划运行处理器时运行。

## 打包与部署

*   然后通过运行下面提到的命令将代码打包到 NAR 文件。
    ```
    mvn clean install
    ```
*   NAR 文件将在 `nifi-<artifactBaseName>-nar/target` 目录中创建。
*   将 NAR 文件复制到 Apache NiFi 的 `lib` 文件夹中并重新启动 NiFi。

## 验证与故障排查

*   成功重启 NiFi 后，检查处理器列表中是否有新的自定义处理器。
*   对于任何错误，请检查 `./logs/nifi.log` 文件。