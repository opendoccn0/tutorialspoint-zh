# Maven - 部署自动化

在项目开发中，部署过程通常包括以下步骤 -

*   将所有正在进行的项目的代码签入`SVN`（版本控制系统）或源代码存储库并对其进行标记。
*   从`SVN`下载完整的源代码。
*   构建应用程序。
*   将构建输出`WAR`或`EAR`文件存储到公共网络位置。
*   从网络获取文件并将文件部署到生产站点。
*   使用日期和应用程序的更新版本号更新了文档。

## 问题陈述

上述部署过程通常涉及多人。一个团队可以处理代码签入，其他团队可以处理构建等。由于涉及手动工作和多团队环境，很可能会错过任何步骤。例如，网络计算机上的旧版本可能不会被替换，并且部署团队会再次部署旧版本。

## 解决方案

通过组合以下内容来自动化部署过程 -

*   `Maven`，用于构建和发布项目。
*   `SubVersion`，源代码存储库，用于管理源代码。
*   远程存储库管理器 (`Jfrog`/`Nexus`) 用于管理项目二进制文件。

## 更新项目 POM.xml

我们将使用`Maven Release`插件来创建自动发布流程。

例如：`bus-core-api`项目`POM.xml`。

```xml
<project xmlns = "http://maven.apache.org/POM/4.0.0" 
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://maven.apache.org/POM/4.0.0 
   http://maven.apache.org/xsd/maven-4.0.0.xsd">
   <modelVersion>4.0.0</modelVersion>
   <groupId>bus-core-api</groupId>
   <artifactId>bus-core-api</artifactId>
   <version>1.0-SNAPSHOT</version>
   <packaging>jar</packaging> 
   <scm>
      <url>http://www.svn.com</url>
      <connection>scm:svn:http://localhost:8080/svn/jrepo/trunk/
      Framework</connection>
      <developerConnection>scm:svn:${username}/${password}@localhost:8080:
      common_core_api:1101:code</developerConnection>
   </scm>
   <distributionManagement>
      <repository>
         <id>Core-API-Java-Release</id>
         <name>Release repository</name>
         <url>http://localhost:8081/nexus/content/repositories/
         Core-Api-Release</url>
      </repository>
   </distributionManagement>
   <build>
      <plugins>
         <plugin>
            <groupId>org.apache.maven.plugins</groupId>
            <artifactId>maven-release-plugin</artifactId>
            <version>2.0-beta-9</version>
            <configuration>
               <useReleaseProfile>false</useReleaseProfile>
               <goals>deploy</goals>
               <scmCommentPrefix>[bus-core-api-release-checkin]-<
               /scmCommentPrefix>
            </configuration>
         </plugin>
      </plugins>
   </build>
</project>
```

在`Pom.xml`中，以下是我们使用的重要元素 -

| 序号 | 元素和描述 |
| --- | --- |
| 1 | `scm`配置`Maven`检出源代码的`SVN`位置。 |
| 2 | `repository`代码构建成功后，构建的`WAR`/`EAR`/`JAR`或任何其他工件将存储的位置。 |
| 3 | `plugin` `maven-release-plugin`配置为自动化部署过程。 |

## Maven 发布插件

`Maven`使用`maven-release-plugin`执行以下有用的任务。

```bash
mvn release:clean
```

如果上次发布过程不成功，它会清理工作区。

```bash
mvn release:rollback
```

如果上次发布过程不成功，则回滚对工作区代码和配置所做的更改。

```bash
mvn release:prepare
```

执行多项操作，例如 -

*   检查是否有任何未提交的本地更改。
*   确保不存在`SNAPSHOT`依赖性。
*   更改应用程序的版本并从版本中删除`SNAPSHOT`以进行发布。
*   将`pom`文件更新到`SVN`。
*   运行测试用例。
*   提交修改后的`POM`文件。
*   在`subversion`中标记代码。
*   增加版本号并附加快照以供将来发布。
*   将修改后的`POM`文件提交到`SVN`。

```bash
mvn release:perform
```

使用先前定义的标签签出代码并运行`Maven`部署目标，以将战争或构建的工件部署到存储库。

我们打开命令控制台，进入`C:\ > MVN >bus-core-api`目录，执行以下`mvn`命令。

```bash
>mvn release:prepare
```

`Maven`将开始构建项目。构建成功后，运行以下`mvn`命令。

```bash
>mvn release:perform
```

构建成功后，您可以在存储库中验证上传的`JAR`文件。