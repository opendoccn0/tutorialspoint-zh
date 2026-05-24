# Apache ActiveMQ - 测试应用程序

* * *

## 启动ActiveMQ服务器

现在让我们启动 ActiveMQ 服务器。转到文件夹**F:/ → Apache → apache-activemq-5.16.4/bin**并输入以下命令。

## 例子

```
F:\Apache\apache-activemq-5.16.4\bin>activemq start

```

## 输出

您将看到类似的输出，并且 ActiveMQ 将开始运行。

```
...
INFO | Apache ActiveMQ 5.16.4 (localhost, ID:DESKTOP-86KD9FC-52669-1645860020983-0:1) started
INFO | For help or more information please see: http://activemq.apache.org
INFO | ActiveMQ WebConsole available at http://127.0.0.1:8161/
INFO | ActiveMQ Jolokia REST API available at http://127.0.0.1:8161/api/jolokia/

```

## 启动生产者应用程序

在 Eclipse 中，右键单击 Producer.java 源，然后选择 Run As > Java Application。生产者应用程序将开始运行，您将看到如下输出 -

```
SLF4J: Failed to load class "org.slf4j.impl.StaticLoggerBinder".
SLF4J: Defaulting to no-operation (NOP) logger implementation
SLF4J: See http://www.slf4j.org/codes.html#StaticLoggerBinder for further details.
Enter message:

```

## 启动消费者应用程序

在 Eclipse 中，右键单击 Consumer.java 源，然后选择 Run As > Java Application。消费者应用程序将开始运行，您将看到如下输出 -

```
SLF4J: Failed to load class "org.slf4j.impl.StaticLoggerBinder".
SLF4J: Defaulting to no-operation (NOP) logger implementation
SLF4J: See http://www.slf4j.org/codes.html#StaticLoggerBinder for further details.

```

## 发信息

在 Producer 控制台窗口中，输入 Hi 并按 Enter 按钮发送消息。

```
SLF4J: Failed to load class "org.slf4j.impl.StaticLoggerBinder".
SLF4J: Defaulting to no-operation (NOP) logger implementation
SLF4J: See http://www.slf4j.org/codes.html#StaticLoggerBinder for further details.
Enter message:
Hi

```

## 接收消息

在消费者控制台窗口中验证是否收到消息。

```
SLF4J: Failed to load class "org.slf4j.impl.StaticLoggerBinder".
SLF4J: Defaulting to no-operation (NOP) logger implementation
SLF4J: See http://www.slf4j.org/codes.html#StaticLoggerBinder for further details.
Received = Hi

```

将 Quit 作为消息发送以终止生产者和消费者控制台窗口会话。

## 确认

现在在浏览器中打开**http://127.0.0.1:8161/admin/ 。**它会要求提供凭据。使用 admin/admin 作为用户名/密码，它将加载 ActiveMQ 管理控制台，您可以在其中检查队列以检查状态。它将显示 2 条已排队并已发送的消息。

![队列](img/af01783f59bdf6851f154555f0affc98.png)