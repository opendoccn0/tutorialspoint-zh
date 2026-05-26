# Maven - 项目文档

***

本教程将教您如何一次性创建应用程序的文档。让我们开始吧，转到`C:/MVN`目录，您已使用前面章节中给出的示例创建了`ConsumerBanking`应用程序。打开`consumerBanking`文件夹并执行以下`mvn`命令。

更新`C:\MVN\consumerBanking`文件夹中的`pom.xml`，如下所示。

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/maven-v4_0_0.xsd">
   <modelVersion>4.0.0</modelVersion>
   <groupId>com.companyname.bank</groupId>
   <artifactId>consumerBanking</artifactId>
   <packaging>jar</packaging>
   <version>1.0-SNAPSHOT</version>
   <name>consumerBanking</name>
   <url>http://maven.apache.org</url>
   <properties>
      <maven.compiler.source>11</maven.compiler.source>
      <maven.compiler.target>11</maven.compiler.target>
   </properties>
   <build>
      <plugins>
         <plugin>
            <groupId>org.apache.maven.plugins</groupId>
            <artifactId>maven-site-plugin</artifactId>
            <version>3.7</version>
         </plugin>
         <plugin>
            <groupId>org.apache.maven.plugins</groupId>
            <artifactId>maven-project-info-reports-plugin</artifactId>
            <version>2.9</version>
         </plugin>
      </plugins>
   </build>
   <dependencies>
      <dependency>
         <groupId>junit</groupId>
         <artifactId>junit</artifactId>
         <version>3.8.1</version>
         <scope>test</scope>
      </dependency>
   </dependencies>
</project>
```

```bash
C:\MVN\consumerBanking>mvn site
```

Maven 将开始构建项目。

```
[INFO] Scanning for projects...
[INFO]
[INFO] ----------------< com.companyname.bank:consumerBanking >----------------
[INFO] Building consumerBanking 1.0-SNAPSHOT
[INFO] --------------------------------[ jar ]---------------------------------
[INFO]
[INFO] --- maven-site-plugin:3.7:site (default-site) @ consumerBanking ---
[WARNING] Input file encoding has not been set, using platform encoding Cp1252, i.e. build is platform dependent!
[INFO] Relativizing decoration links with respect to localized project URL: http://maven.apache.org
[INFO] Rendering site with org.apache.maven.skins:maven-default-skin:jar:1.2 skin.
[INFO] ------------------------------------------------------------------------
[INFO] BUILD SUCCESS
[INFO] ------------------------------------------------------------------------
[INFO] Total time:  5.850 s
[INFO] Finished at: 2021-12-13T17:49:56+05:30
[INFO] ------------------------------------------------------------------------
```

您的项目文档现已准备就绪。Maven 已在目标目录中创建了一个站点。

![文档站点页面](img/d0e4e988b3b1de17546397dab23a22d7.png)

打开`C:\MVN\consumerBanking\target\site`文件夹。单击`index.html`查看文档。

![消费者网页](img/434ec8f431871d47b4191eac6b9ec964.png)

[Maven 使用名为Doxia](https://maven.apache.org/doxia/index.html)的文档处理引擎创建文档，该引擎将多种源格式读取到通用文档模型中。要为您的项目编写文档，您可以采用`Doxia`解析的以下几种常用格式编写内容。

| 格式名称 | 描述 | 参考 |
| --- | --- | --- |
| X文档 | Maven 1.x 文档格式 | [https://jakarta.apache.org/site](https://jakarta.apache.org/site/jakarta-site2.html) |
| FML | 用于常见问题文档 | [https://maven.apache.org](https://maven.apache.org/doxia/references/fml-format.html) |