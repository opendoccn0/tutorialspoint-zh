# Spring Boot CLI - 创建项目

* * *

Spring Boot CLI 可用于使用 init 命令创建一个新项目，并以 maven 作为默认构建工具。Maven 将使用[https://start.spring.io](https://start.spring.io)服务。在下面的示例中，我们将使用 thymeleaf 创建一个 Web 应用程序。转到**E:\Test**文件夹并输入以下命令 -

```
E:/Test> spring init --dependencies = web,thymeleaf MavenApplication.zip

```

上面的命令将生成以下输出 -

```
Using service at https://start.spring.io
Content saved to MavenApplication.zip

```

## 创建 Gradle 项目

**我们也可以通过将--build**设置为 gradle 来创建基于 Gradle 的项目。为了更好地理解这一点，请考虑下面给出的示例。转到**E:\Test**文件夹并输入以下命令 -

```
E:/Test> spring init --build = gradle 
--java-version = 1.8 --dependencies = web,thymeleaf 
--packaging = war GradleApplication.zip

```

上面的命令将生成以下输出 -

```
Using service at https://start.spring.io
Content saved to GradleApplication.zip

```