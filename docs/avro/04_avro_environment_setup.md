# AVRO - 环境设置

* * *

Apache 软件基金会为 Avro 提供了各种版本。您可以从 Apache 镜像下载所需的版本。让我们看看如何设置与 Avro 一起工作的环境 -

## 下载 Avro

要下载 Apache Avro，请继续执行以下操作 -

*   打开网页[Apache.org](http://avro.apache.org/.)。您将看到 Apache Avro 的主页，如下所示 -

![阿夫罗主页](img/21b22665713b8de59e683c55ae6719f9.png)

*   单击项目→发布。您将获得一个版本列表。

*   选择最新版本，您将看到下载链接。

*   [mirror.nexcess](http://mirror.nexcess.net/apache/avro/stable/)是您可以找到 Avro 支持的不同语言的所有库的列表的链接之一，如下所示 -

![Avro 语言支持](img/00531e7243b0335bed647cf7a6058766.png)

您可以选择并下载所提供的任何语言的库。在本教程中，我们使用 Java。因此，下载 jar 文件**avro-1.7.7.jar**和**avro-tools-1.7.7.jar**。

## Avro 与 Eclipse

要在 Eclipse 环境中使用 Avro，您需要按照以下步骤操作 -

*   **步骤1.**打开eclipse。

*   **步骤2.**创建一个项目。

*   **步骤 3.**右键单击​​项目名称。您将得到一个快捷菜单。

*   **步骤 4.**单击**“构建路径”**。它会引导您进入另一个快捷菜单。

*   **步骤 5.**单击**“配置构建路径...”**您可以看到项目的“属性”窗口，如下所示 -

![Avro 的属性](img/fa9445f8c0606f8cc02f7c1bddb6eea7.png)

*   **步骤 6.**在“库”选项卡下，单击**“添加外部 JAR...”**按钮。

*   **步骤7.**选择您下载的jar文件**avro-1.77.jar 。**

*   **步骤 8.**单击**“确定”**。

## Avro 与 Maven

您还可以使用 Maven 将 Avro 库添加到您的项目中。下面给出的是 Avro 的 pom.xml 文件。

```
<project xmlns="http://maven.apache.org/POM/4.0.0" xmlns:xsi="   http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">

   <modelVersion>4.0.0</modelVersion>
   <groupId>Test</groupId>
   <artifactId>Test</artifactId>
   <version>0.0.1-SNAPSHOT</version>

   <build>
      <sourceDirectory>src</sourceDirectory>
      <plugins>
         <plugin>
            <artifactId>maven-compiler-plugin</artifactId>
            <version>3.1</version>

            <configuration>
               <source>1.7</source>
               <target>1.7</target>
            </configuration>

         </plugin>
      </plugins>
   </build>

   <dependencies>
      <dependency>
         <groupId>org.apache.avro</groupId>
         <artifactId>avro</artifactId>
         <version>1.7.7</version>
      </dependency>

      <dependency>
         <groupId>org.apache.avro</groupId>
         <artifactId>avro-tools</artifactId>
         <version>1.7.7</version>
      </dependency>

      <dependency>
         <groupId>org.apache.logging.log4j</groupId>
         <artifactId>log4j-api</artifactId>
         <version>2.0-beta9</version>
      </dependency>

      <dependency>
         <groupId>org.apache.logging.log4j</groupId>
         <artifactId>log4j-core</artifactId>
         <version>2.0-beta9</version>
      </dependency>

   </dependencies>

</project>

```

## 设置类路径

要在 Linux 环境中使用 Avro，请下载以下 jar 文件 -

*   avro-1.77.jar
*   avro-tools-1.77.jar
*   log4j-api-2.0-beta9.jar
*   og4j-core-2.0.beta9.jar。

将这些文件复制到一个文件夹中，并将类路径设置为该文件夹的 . **/bashrc**文件如下所示。

```
#class path for Avro
export CLASSPATH=$CLASSPATH://home/Hadoop/Avro_Work/jars/*

```

![设置类路径](img/c02d2e5780eff217f01b3241e57cae82.png)