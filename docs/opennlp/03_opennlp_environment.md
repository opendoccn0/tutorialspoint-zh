# OpenNLP - 环境

* * *

在本章中，我们将讨论如何在系统中设置 OpenNLP 环境。让我们从安装过程开始。

## 安装 OpenNLP

以下是在系统中下载**Apache OpenNLP 库**的步骤。

**步骤 1** -单击以下链接打开**Apache OpenNLP**的主页- [https://opennlp.apache.org/](https://opennlp.apache.org/)。

![Apache OpenNLP](img/aab3bc60e6923e90796a2fcad98a0f44.png)

**步骤 2** - 现在，单击**“下载”**链接。单击后，您将被定向到一个页面，您可以在其中找到各种镜像，这些镜像会将您重定向到 Apache Software Foundation Distribution 目录。

**步骤 3** - 在此页面中，您可以找到下载各种 Apache 发行版的链接。浏览它们并找到 OpenNLP 发行版并单击它。

![分配](img/8d2b1beb37b93fcd41a293188d9bc492.png)

**步骤 4** - 单击后，您将被重定向到可以看到 OpenNLP 发行版索引的目录，如下所示。

![Opennlp索引](img/c9345ecf10405553b22b3e1514191955.png)

单击可用发行版中的最新版本。

**步骤 5** - 每个发行版都提供各种格式的 OpenNLP 库的源文件和二进制文件。下载源文件和二进制文件**apache-opennlp-1.6.0-bin.zip**和**apache-opennlp1.6.0-src.zip**（适用于 Windows）。

![OpenNLP 的源文件和二进制文件](img/85869545c8273d6be77a6949a08ecf02.png)

## 设置类路径

下载OpenNLP库后，需要将其路径设置为**bin**目录。假设您已将OpenNLP库下载到系统的E盘。

现在，请按照下面给出的步骤操作 -

**步骤 1** - 右键单击​​“我的电脑”并选择“属性”。

**步骤 2** - 单击“高级”选项卡下的“环境变量”按钮。

**步骤 3** - 选择**路径**变量并单击**编辑**按钮，如以下屏幕截图所示。

![系统变量路径](img/f88788fa8cafa6edea51e0fc9c1577cd.png)

**步骤 4** - 在编辑环境变量窗口中，单击**新建按钮并添加 OpenNLP 目录****E:\apache-opennlp-1.6.0\bin**的路径，然后单击**确定**按钮，如以下屏幕截图所示。

![编辑环境变量窗口](img/9bb6409cf0d2a0a35f1b081afc5e3bc5.png)

## Eclipse 安装

**您可以通过设置 JAR 文件的构建路径**或使用**pom.xml**来设置 OpenNLP 库的 Eclipse 环境。

### 设置 JAR 文件的构建路径

按照下面给出的步骤在 Eclipse 中安装 OpenNLP -

**步骤 1** - 确保您的系统中安装了 Eclipse 环境。

**步骤 2** - 打开 Eclipse。点击文件→新建→打开一个新项目，如下图。

![新项目](img/5d5b5d899b3648b8a61da4a7dec75274.png)

**步骤 3** - 您将获得**新建项目**向导。在此向导中，选择 Java 项目并单击**“下一步”**按钮继续。

![Java项目](img/49b1c2df3460055c2a904906163f4320.png)

**步骤 4** - 接下来，您将获得**新建 Java 项目向导**。这里，需要新建一个项目，点击**Next**按钮，如下图。

![我的项目](img/149e329f759518cb5caf5e1e6551c32f.png)

**步骤 5** - 创建新项目后，右键单击它，选择**构建路径**，然后单击**配置构建路径**。

![配置构建路径](img/7f94ab49933c34a99da20bb329e591cb.png)

**步骤 6** - 接下来，您将获得**Java 构建路径**向导。在这里，单击**“添加外部 JAR”**按钮，如下所示。

![Java 构建路径](img/dec606d0ee64d8ae381d5053a003cdb0.png)

**步骤 7** - 选择位于**apache-opennlp-1.6.0 文件夹的****lib**文件夹中的jar 文件**opennlp-tools-1.6.0.jar**和**opennlp-uima-1.6.0.jar**。

****![Opennlp 工具](img/270c5e233f85ef9bb7db5bc55645cbfd.png)

单击上面屏幕中的**“打开”**按钮后，所选文件将添加到您的库中。

![添加外部 JAR](img/331c161c13f5ca4aa501cedc3d5ce2b4.png)

单击**“确定”**后，您将成功将所需的 JAR 文件添加到当前项目，并且可以通过展开引用的库来验证这些添加的库，如下所示。

![示例工作区](img/e34524e5f18a5766d9b342d0370837bc.png)

### 使用 pom.xml

将项目转换为 Maven 项目，并将以下代码添加到其**pom.xml**中。

```
<project xmlns="http://maven.apache.org/POM/4.0.0" 
xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" 
xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 
http://maven.apache.org/xsd/maven-4.0.0.xsd"> 
   <modelVersion>4.0.0</modelVersion> 
   <groupId>myproject</groupId> 
   <artifactId>myproject</artifactId> 
   <version>0.0.1-SNAPSHOT</version> 
   <build> 
      <sourceDirectory>src</sourceDirectory> 
      <plugins> 
         <plugin> 
            <artifactId>maven-compiler-plugin</artifactId> 
            <version>3.5.1</version> 
            <configuration> 
               <source>1.8</source> 
               <target>1.8</target> 
            </configuration> 
         </plugin> 
      </plugins> 
   </build> 
   <dependencies>  
      <dependency> 
         <groupId>org.apache.opennlp</groupId> 
         <artifactId>opennlp-tools</artifactId> 
         <version>1.6.0</version> 
     </dependency> 
     <dependency> 
         <groupId>org.apache.opennlp</groupId> 
         <artifactId>opennlp-uima</artifactId> 
         <version>1.6.0</version> 
      </dependency>      
  </dependencies>  
</project> 

```****