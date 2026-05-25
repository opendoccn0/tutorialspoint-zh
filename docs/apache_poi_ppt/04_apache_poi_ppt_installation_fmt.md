# Apache POI PPT - 安装

本章将带您完成在基于 `Windows` 和 `Linux` 的系统上设置 Apache POI 的过程。只需几个简单的步骤，即可轻松安装 Apache POI 并与您当前的 Java 环境集成，无需任何复杂的设置过程。安装时需要用户管理。

## 系统要求

| JDK | Java SE 2 JDK 1.5 或更高版本 |
| 记忆 | 1 GB RAM（推荐） |
| 磁盘空间 | 无最低要求 |
| 操作系统版本 | `Windows` XP或以上、`Linux` |

现在让我们继续执行安装 Apache POI 的步骤。

## 第 1 步 - 验证您的 Java 安装

首先，您需要在系统上安装 Java 软件开发工具包 (SDK)。要验证这一点，请根据您正在使用的平台执行这两个命令中的任意一个。

如果 Java 安装已正确完成，那么它将显示 Java 安装的当前版本和规范。下表给出了示例输出。

java 版本“11.0.11”2021-04-20 LTS

Java(TM) SE 运行时环境 18.9（内部版本 11.0.11+9-LTS-194）

Java HotSpot(TM) 64 位服务器 VM 18.9（内部版本 11.0.11+9-LTS-194，混合模式）

| 平台 | 命令 | 样本输出 |
| `Windows` | 打开命令控制台并输入 -`>java –版本` | java 版本“11.0.11”2021-04-20 LTS打开JDK运行时环境18.9（内部版本11.0.11+9-LTS-194）打开JDK 64位服务器VM（内部版本11.0.11+9-LTS-194，混合模式） |
| `Linux` | 打开命令终端并输入 -`$java –版本` | java 版本“11.0.11”2021-04-20 LTS打开JDK运行时环境18.9（内部版本11.0.11+9-LTS-194）打开JDK 64位服务器VM（内部版本11.0.11+9-LTS-194，混合模式） |

*   我们假设本教程的读者已在其系统上安装了 Java SDK 版本 11.0.11。
*   如果您没有 Java SDK，请从[www.oracle.com/technetwork/java/javase/downloads/index.html](https://www.oracle.com/technetwork/java/javase/downloads/index.html)下载其当前版本并进行安装。

## 第 2 步 - 设置您的 Java 环境

将环境变量 `JAVA_HOME` 设置为指向计算机上安装 Java 的基本目录位置。例如，

| 先生。 | 平台及描述 |
| 1 | `Windows`将 `JAVA_HOME` 设置为 `C:\ProgramFiles\java\jdk11.0.11` |
| 2 | `Linux`导出 `JAVA_HOME = /usr/local/java-current` |

将 Java 编译器位置的完整路径附加到系统路径。

| 先生。 | 平台及描述 |
| 1 | `Windows`将字符串“`C:\Program Files\Java\jdk11.0.11\bin`”附加到系统变量 `PATH` 的末尾。 |
| 2 | `Linux`导出 `PATH=$PATH:$JAVA_HOME/bin/` |

如上所述，从命令提示符处执行命令`java -version`。

## 步骤 3 - 安装 Apache POI 库

[从https://poi.apache.org/download.html](https://poi.apache.org/download.html)下载最新版本的 Apache POI ，并将其内容解压缩到一个文件夹，从该文件夹中可以将所需的库链接到您的 Java 程序。让我们假设这些文件收集在 `C` 驱动器上的文件夹中。

`将所需jar`的完整路径添加到 `CLASSPATH` 中，如下所示。

| 先生。 | 平台及描述 |
| 1 | `Windows`将以下字符串附加到用户变量的末尾类路径 -`C:\poi-bin-5.1.0\poi-5.1.0.jar;C:\poi-bin-5.1.0\poi-ooxml-5.1.0.jar;C:\poi-bin-5.1.0\poi-ooxml-full-5.1.0.jar;C:\poi-bin-5.1.0\lib\commons-codec-1.15.jar;C:\poi-bin-5.1.0\lib\commons-collections4-4.4.jar;C:\poi-bin-5.1.0\lib\commons-io-2.11.0.jar;C:\poi-bin-5.1.0\lib\commons-math3-3.6.1.jar;C:\poi-bin-5.1.0\lib\log4j-api-2.14.1.jar;C:\poi-bin-5.1.0\lib\SparseBitSet-1.2.jar;C\poi-bin-5.1.0\ooxml-lib\commons-compress-1.21.jarC\poi-bin-5.1.0\ooxml-lib\commons-logging-1.2.jarC\poi-bin-5.1.0\ooxml-lib\curvesapi-1.06.jarC\poi-bin-5.1.0\ooxml-lib\slf4j-api-1.7.32.jarC\poi-bin-5.1.0\ooxml-lib\xmlbeans-5.0.2.jar` |
| 2 | `Linux`导出 `CLASSPATH = $CLASSPATH：/usr/share/poi-bin-5.1.0/poi-5.1.0.jar.tar：/usr/share/poi-bin-5.1.0/poi-ooxml-5.1.0.tar：/usr/share/poi-bin-5.1.0/poi-ooxml-full-5.1.0.tar：/usr/share/poi-bin-5.1.0/lib/commons-codec-1.15.jar.tar：/usr/share/poi-bin-5.1.0/lib/commons-collections4-4.4.tar：/usr/share/poi-bin-5.1.0/lib/commons-io-2.11.0.tar：/usr/share/poi-bin-5.1.0/lib/commons-math3-3.6.1.tar：/usr/share/poi-bin-5.1.0/lib/log4j-api-2.14.1.tar：/usr/share/poi-bin-5.1.0/lib/SparseBitSet-1.2.tar：/usr/share/poi-bin-5.1.0/oox​​ml-lib/commons-compress-1.21.tar：/usr/share/poi-bin-5.1.0/oox​​ml-lib/commons-logging-1.2.tar：/usr/share/poi-bin-5.1.0/oox​​ml-lib/curvesapi-1.06.tar：/usr/share/poi-bin-5.1.0/oox​​ml-lib/slf4j-api-1.7.32.tar：/usr/share/poi-bin-5.1.0/oox​​ml-lib/xmlbeans-5.0.2.tar：` |

## pom.xml

以下是用于运行本教程中的程序的 `pom.xml` 文件。

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" 
xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
   <modelVersion>4.0.0</modelVersion>
   <groupId>ApachePoiPPT</groupId>
   <artifactId>ApachePoiPPT</artifactId>
   <version>0.0.1-SNAPSHOT</version>
   <build>
      <sourceDirectory>src</sourceDirectory>
      <plugins>
         <plugin>
            <artifactId>maven-compiler-plugin</artifactId>
            <version>3.8.1</version>
            <configuration>
               <source>11</source>
               <target>11</target>
               <compilerArgs>
                  <arg>--add-modules</arg>
                  <arg>java.se,java.desktop</arg>
               </compilerArgs>
            </configuration>
         </plugin>
      </plugins>
   </build>
   <dependencies>  
      <dependency>
         <groupId>org.apache.poi</groupId>
         <artifactId>poi</artifactId>
         <version>5.1.0</version>
      </dependency>
      <dependency>
         <groupId>org.apache.poi</groupId>
         <artifactId>poi-ooxml</artifactId>
         <version>5.1.0</version>
      </dependency>    
   </dependencies>
</project>
```