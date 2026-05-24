# Maven - 快照

* * *

大型软件应用程序通常由多个模块组成，并且多个团队在同一应用程序的不同模块上工作是常见的情况。例如，假设一个团队正在开发应用程序的前端作为 app-ui 项目 (app-ui.jar:1.0)，并且他们正在使用数据服务项目 (data-service.jar:1.0)。

现在，从事数据服务工作的团队可能正在快速进行错误修复或增强，并且他们几乎每隔一天就会将库发布到远程存储库。

现在，如果数据服务团队每隔一天上传一个新版本，那么就会出现以下问题 -

*   数据服务团队每次发布更新的代码时都应告知应用程序用户界面团队。

*   app-ui 团队需要定期更新其 pom.xml 以获得更新版本。

为了处理这种情况，**SNAPSHOT**概念就发挥了作用。

## 什么是快照？

SNAPSHOT 是一个特殊版本，表示当前的开发副本。与常规版本不同，Maven 会在每个构建的远程存储库中检查新的快照版本。

现在，数据服务团队每次都会将其更新代码的快照发布到存储库，例如数据服务：1.0-SNAPSHOT，替换旧的快照 jar。

## 快照与版本

对于版本，如果 Maven 一旦下载了提到的版本，例如 data-service:1.0，它永远不会尝试下载存储库中可用的较新的 1.0。要下载更新的代码，请将数据服务版本升级到1.1。

对于 SNAPSHOT，每次 app-ui 团队构建项目时，Maven 都会自动获取最新的 SNAPSHOT (data-service:1.0-SNAPSHOT)。

## 应用程序-ui pom.xml

**app-ui**项目正在使用 data-service 的 1.0-SNAPSHOT。

```
<project xmlns = "http://maven.apache.org/POM/4.0.0" 
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://maven.apache.org/POM/4.0.0 
   http://maven.apache.org/xsd/maven-4.0.0.xsd">
   <modelVersion>4.0.0</modelVersion>
   <groupId>app-ui</groupId>
   <artifactId>app-ui</artifactId>
   <version>1.0</version>
   <packaging>jar</packaging>
   <name>health</name>
   <url>http://maven.apache.org</url>
   <properties>
      <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
   </properties>
   <dependencies>
      <dependency>
      <groupId>data-service</groupId>
         <artifactId>data-service</artifactId>
         <version>1.0-SNAPSHOT</version>
         <scope>test</scope>
      </dependency>
   </dependencies>
</project>

```

## 数据服务 pom.xml

**数据服务**项目正在针对每个细微更改发布 1.0-SNAPSHOT。

```
<project xmlns = "http://maven.apache.org/POM/4.0.0" 
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://maven.apache.org/POM/4.0.0 
   http://maven.apache.org/xsd/maven-4.0.0.xsd">
   <modelVersion>4.0.0</modelVersion>
   <groupId>data-service</groupId>
   <artifactId>data-service</artifactId>
   <version>1.0-SNAPSHOT</version>
   <packaging>jar</packaging>
   <name>health</name>
   <url>http://maven.apache.org</url>
   <properties>
      <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
   </properties>
</project>

```

尽管对于 SNAPSHOT，Maven 每天都会自动获取最新的 SNAPSHOT，但您可以使用 -U 切换到任何 Maven 命令来强制 Maven 下载最新的快照版本。

```
mvn clean package -U

```

我们打开命令控制台，进入**C:\ > MVN > app-ui**目录并执行以下**mvn**命令。

```
C:\MVN\app-ui>mvn clean package -U

```

下载最新的数据服务快照后，Maven 将开始构建项目。

```
[INFO] Scanning for projects...
[INFO]--------------------------------------------
[INFO] Building consumerBanking
[INFO]    task-segment: [clean, package]
[INFO]--------------------------------------------
[INFO] Downloading data-service:1.0-SNAPSHOT
[INFO] 290K downloaded.
[INFO] [clean:clean {execution: default-clean}]
[INFO] Deleting directory C:\MVN\app-ui\target
[INFO] [resources:resources {execution: default-resources}]

[WARNING] Using platform encoding (Cp1252 actually) to copy filtered resources,
i.e. build is platform dependent!

[INFO] skip non existing resourceDirectory C:\MVN\app-ui\src\main\resources
[INFO] [compiler:compile {execution:default-compile}]
[INFO] Compiling 1 source file to C:\MVN\app-ui\target\classes
[INFO] [resources:testResources {execution: default-testResources}]

[WARNING] Using platform encoding (Cp1252 actually) to copy filtered resources,
i.e. build is platform dependent!

[INFO] skip non existing resourceDirectory C:\MVN\app-ui\src\test\resources
[INFO] [compiler:testCompile {execution: default-testCompile}]
[INFO] Compiling 1 source file to C:\MVN\app-ui\target\test-classes
[INFO] [surefire:test {execution: default-test}]
[INFO] Surefire report directory: C:\MVN\app-ui\target\
surefire-reports

--------------------------------------------------
 T E S T S
--------------------------------------------------

Running com.companyname.bank.AppTest
Tests run: 1, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.027 sec

Results :

Tests run: 1, Failures: 0, Errors: 0, Skipped: 0

[INFO] [jar:jar {execution: default-jar}]
[INFO] Building jar: C:\MVN\app-ui\target\
app-ui-1.0-SNAPSHOT.jar
[INFO]--------------------------------------------------------
[INFO] BUILD SUCCESSFUL
[INFO]--------------------------------------------------------
[INFO] Total time: 2 seconds
[INFO] Finished at: 2015-09-27T12:30:02+05:30
[INFO] Final Memory: 16M/89M
[INFO]------------------------------------------------------------------------

```