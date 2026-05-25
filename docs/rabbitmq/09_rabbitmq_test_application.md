# RabbitMQ - 测试应用程序

* * *

## 启动生产者应用程序

在 Eclipse 中，右键单击 Producer.java 源，然后选择 Run As → Java Application。生产者应用程序将开始运行，您将看到如下输出 -

```
Enter message:

```

## 启动消费者应用程序

在 Eclipse 中，右键单击 Consumer.java 源，然后选择 Run As → Java Application。消费者应用程序将开始运行，您将看到如下输出 -

```
Waiting for messages. To exit press CTRL+C

```

## 发信息

在 Producer 控制台窗口中，输入 Hi 并按 Enter 按钮发送消息。

```
Enter message:
Hi

```

## 接收消息

在消费者控制台窗口中验证是否收到消息。

```
Waiting for messages. To exit press CTRL+C
Received = Hi

```

发送 Quit 作为消息来终止生产者窗口会话并终止客户端窗口会话。

## 确认

现在在浏览器中打开**http://rabbitmq:15672/ 。**它会要求提供凭据。使用 guest/guest 作为用户名/密码，它将加载 RabbitMQ 管理控制台，您可以在其中检查队列以检查状态。它将显示排队和传递的消息。

![队列](img/a922899fef111745099d597b2ba1a198.png)