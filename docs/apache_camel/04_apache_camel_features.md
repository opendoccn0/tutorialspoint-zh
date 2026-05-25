# Apache Camel - 功能

* * *

了解了 Apache Camel 的概述后，现在让我们深入研究它的功能，看看它提供了什么。我们已经知道 Apache Camel 是一个开源 Java 框架，本质上提供了各种 EIP 的实现。Camel 通过提供与多种传输和 API 的连接，使集成变得更加容易。例如，您可以轻松地将 JMS 路由到 JSON、JSON 路由到 JMS、HTTP 路由到 JMS、FTP 路由到 JMS，甚至 HTTP 路由到 HTTP，以及连接到微服务。您只需在两端提供适当的端点即可。Camel 是可扩展的，因此将来可以轻松地将更多端点添加到框架中。

要将 EIP 和传输连接在一起，您可以使用领域特定语言 (DSL)，例如 Java、Scala 和 Groovy。典型的 Java 路由规则可能如下所示：

```
from ("file:/order").to("jms:orderQueue");

```

**此路由规则从订单**目录加载文件，使用文件内容创建 JMS 消息，并将该消息发送到名为**orderQueue**的队列。

以下是 Camel 的一些最重要的功能，您会发现它们在开发 Camel 应用程序时非常有用 -

*   Camel 支持用于此类消息转换的可插入[数据](https://camel.apache.org/data-format.html)格式和类型转换器，因此将来可以添加新的格式和转换器。目前，它支持多种流行的格式和转换器；仅举几例 - CSV、EDI、JAXB、JSON、XmlBeans、XStream、Flatpack、Zip。

*   Camel 支持可插入[语言](https://camel.apache.org/languages.html)在 DSL 中编写谓词。一些受支持的语言包括 JavaScript、Groovy、Python、PHP、Ruby、SQL、XPath、XQuery。

*   Camel 支持 POJO 模型，以便您可以在不同的点插入 Javabean。

*   Camel 通过使用消息传递来简化此类大型分布式异步系统的测试。

现在让我们了解Camel的架构，看看各种功能是如何实现的。