# Jenkins - 概述

***

## 为什么是Jenkins？

Jenkins 是一个允许`持续集成的`软件。Jenkins 将安装在将进行中央构建的服务器上。以下流程图演示了 Jenkins 工作原理的一个非常简单的工作流程。

![为什么选择Jenkins](img/639d35e76fb71eeb92d8224844d32bf2.png)

**有时，除了 Jenkins 之外，人们还可能会看到`Hudson`的身影。** `Hudson` 是一个非常流行的基于 Java 的开源持续集成工具，由 Sun Microsystems 开发，后来被 Oracle 收购。Oracle 收购 Sun 后，从 `Hudson` 源代码创建了一个分支，从而引入了 Jenkins。

## 什么是持续集成？

持续集成是一种开发实践，要求开发人员定期将代码集成到共享存储库中。这个概念旨在消除在构建生命周期中发现稍后出现的问题的问题。持续集成需要开发人员频繁构建。常见的做法是，每当发生代码提交时，就应该触发构建。

## 系统要求

| 项目 | 要求 |
| :--- | :--- |
| `JDK` | `JDK 1.5` 或以上 |
| `记忆` | `2 GB` 内存（推荐） |
| `磁盘空间` | 没有最低要求。请注意，由于所有构建都将存储在 Jenkins 计算机上，因此必须确保有足够的磁盘空间可用于构建存储。 |
| `操作系统版本` | Jenkins 可以安装在 `Windows`、`Ubuntu/Debian`、`Red Hat/Fedora/CentOS`、`Mac OS X`、`openSUSE`、`FReeBSD`、`OpenBSD`、`Gentoo` 上。 |
| `Java容器` | `WAR` 文件可以在任何支持 `Servlet 2.4/JSP 2.0` 或更高版本的容器中运行。（例如 `Tomcat 5`）。 |