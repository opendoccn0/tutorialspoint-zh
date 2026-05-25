# Spring Boot - 创建 Docker 镜像

* * *

Docker 是一种容器管理服务，可简化构建和部署。如果您是 Docker 的初学者，您可以通过此链接详细了解 - [https://www.tutorialspoint.com/docker/index.htm](/docker/index.htm)

在本章中，我们将了解如何使用 Maven 和 Gradle 依赖项为 Spring Boot 应用程序创建 Docker 映像。

## 创建 Dockerfile

**首先，在src/main/docker**目录下创建一个名为**Dockerfile**的文件，其内容如下所示。请注意，此文件对于创建 Docker 映像非常重要。

 **```
FROM java:8
VOLUME /tmp
ADD dockerapp-0.0.1-SNAPSHOT.jar app.jar
RUN bash -c 'touch /app.jar'
ENTRYPOINT ["java","-Djava.security.egd=file:/dev/./urandom","-jar","/app.jar"]

```

## 梅文

对于 Maven，将 Docker Maven 插件添加到构建配置文件**pom.xml中**

```
<properties>
   <docker.image.prefix>spring-boot-tutorialspoint</docker.image.prefix>
</properties>

<build>
   <plugins>
      <plugin>
         <groupId>com.spotify</groupId>
         <artifactId>docker-maven-plugin</artifactId>
         <version>1.0.0</version>

         <configuration>
            <imageName>${docker.image.prefix}/${project.artifactId}</imageName>
            <dockerDirectory>src/main/docker</dockerDirectory>
            <resources>
               <resource>
                  <directory>${project.build.directory}</directory>
                  <include>${project.build.finalName}.jar</include>
               </resource>
            </resources>
         </configuration>
      </plugin>

      <plugin>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-maven-plugin</artifactId>
      </plugin>
   </plugins>

</build>

```

完整的 pom.xml 文件如下 -

```
<?xml version = "1.0" encoding = "UTF-8"?>
<project xmlns = "http://maven.apache.org/POM/4.0.0" 
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://maven.apache.org/POM/4.0.0 
   http://maven.apache.org/xsd/maven-4.0.0.xsd">

   <modelVersion>4.0.0</modelVersion>
   <groupId>com.tutorialspoint</groupId>
   <artifactId>dockerapp</artifactId>
   <version>0.0.1-SNAPSHOT</version>
   <packaging>jar</packaging>
   <name>dockerapp</name>
   <description>Demo project for Spring Boot</description>

   <parent>
      <groupId>org.springframework.boot</groupId>
      <artifactId>spring-boot-starter-parent</artifactId>
      <version>1.5.9.RELEASE</version>
      <relativePath /> <!-- lookup parent from repository -->
   </parent>

   <properties>
      <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
      <project.reporting.outputEncoding>UTF-8</project.reporting.outputEncoding>
      <java.version>1.8</java.version>
      <docker.image.prefix>spring-boot-tutorialspoint</docker.image.prefix>
   </properties>

   <dependencies>
      <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-web</artifactId>
      </dependency>
      <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
   </dependencies>

   <build>
      <plugins>
         <plugin>
            <groupId>com.spotify</groupId>
            <artifactId>docker-maven-plugin</artifactId>
            <version>1.0.0</version>

            <configuration>
               <imageName>${docker.image.prefix}/${project.artifactId}</imageName>
               <dockerDirectory>src/main/docker</dockerDirectory>
               <resources>
                  <resource>
                     <directory>${project.build.directory}</directory>
                     <include>${project.build.finalName}.jar</include>
                  </resource>
               </resources>
            </configuration>
         </plugin>

         <plugin>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-maven-plugin</artifactId>
         </plugin>
      </plugins>
   </build>

</project>

```

现在，您可以使用 Maven 命令**mvn package docker:build来运行应用程序**

![MVN 包 Docker 构建](img/d16f75b06ab4daa415245ed705291816.png)

**注意- 在****tcp://localhost:2375**上启用 Expose 守护进程，无需 TLS。

构建成功后，您可以在控制台上看到输出，如下所示 -

![MVN 包 Docker 输出](img/a11cceb3e907159f53938c99b9ddbade.png)

现在，通过使用 docker images 命令查看 Docker 镜像，并在控制台上查看镜像信息。

![Docker 镜像命令](img/7671a811c987df9b822ccb989a4cbd70.png)

## 摇篮

要使用Gradle构建配置构建Docker镜像，我们需要添加**docker**插件，并需要编写任务**buildDocker**来创建Docker镜像。

Gradle Docker 配置的代码如下。

```
buildscript {
   .....
   dependencies {
      .....
      classpath('se.transmode.gradle:gradle-docker:1.2')
   }
}

group = 'spring-boot-tutorialspoint'

.....
apply plugin: 'docker'

task buildDocker(type: Docker, dependsOn: build) {
   applicationName = jar.baseName
   dockerfile = file('src/main/docker/Dockerfile')
   doFirst {
      copy {
         from jar
         into stageDir
      }
   }
}

```

下面给出了完整的 build.gradle 文件。

```
buildscript {
   ext {
      springBootVersion = '1.5.9.RELEASE'
   }
   repositories {
      mavenCentral()
   }
   dependencies {
      classpath("org.springframework.boot:spring-boot-gradle-plugin:${springBootVersion}")
      classpath('se.transmode.gradle:gradle-docker:1.2')
   }
}

group = 'spring-boot-tutorialspoint'

apply plugin: 'java'
apply plugin: 'eclipse'
apply plugin: 'org.springframework.boot'
apply plugin: 'docker'

group = 'com.tutorialspoint'
version = '0.0.1-SNAPSHOT'
sourceCompatibility = 1.8

repositories {
   mavenCentral()
}
dependencies {
   compile('org.springframework.boot:spring-boot-starter-web')
   testCompile('org.springframework.boot:spring-boot-starter-test')
}
task buildDocker(type: Docker, dependsOn: build) {
   applicationName = jar.baseName
   dockerfile = file('src/main/docker/Dockerfile')
   doFirst {
      copy {
         from jar
         into stageDir
      }
   }
}

```

现在，使用下面所示的命令创建一个 Docker 映像 -

```
gradle build buildDocker

```

![Gradle 构建 Docker](img/59d962684f78b7e018c0da7145e5d2ff.png)

执行命令后，您可以在控制台窗口中看到 BUILD SUCCESSFUL 日志。

![Docker 构建成功](img/8ef40841ff2dbfd060bd48d133577d62.png)

**现在，通过使用 docker images**命令查看 Docker 镜像，并在控制台上查看镜像的信息。

![使用 DockerImages 获取图像信息](img/e3f3af15bee0ba9a26193a5e7cc9b03e.png)**