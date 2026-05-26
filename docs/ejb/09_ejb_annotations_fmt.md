# EJB - 注释

Java 5.0 中引入了注解。使用注释的目的是在类中附加附加信息或在其源代码中附加类的元数据。在 EJB 3.0 中，注释用于描述 EJB 类中的配置元数据。通过这种方式，EJB 3.0 消除了在配置 XML 文件中描述配置数据的需要。

EJB 容器使用编译器工具通过读取这些注释来生成所需的工件，例如接口、部署描述符。以下是常用注释的列表。

| 序列号 | 姓名 | 描述 |
| :--- | :--- | :--- |
| 1 | `javax.ejb Stateless` | 指定给定的 EJB 类是无状态会话 Bean。**属性** <br> *   `name` - 用于指定会话 bean 的名称。<br> *   `mappedName` - 用于指定会话 bean 的 JNDI 名称。<br> *   `description` - 用于提供会话 bean 的描述。 |
| 2 | `javax.ejb Stateful` | 指定给定的 EJB 类是有状态会话 Bean。**属性** <br> *   `name` - 用于指定会话 bean 的名称。<br> *   `mappedName` - 用于指定会话 bean 的 JNDI 名称。<br> *   `description` - 用于提供会话 bean 的描述。 |
| 3 | `javax.ejb MessageDrivenBean` | 指定给定的 EJB 类是消息驱动的 Bean。**属性** <br> *   `name` - 用于指定消息驱动 bean 的名称。<br> *   `messageListenerInterface` - 用于指定消息驱动 bean 的消息侦听器接口。<br> *   `activateConfig` - 用于指定消息驱动 bean 的操作环境中消息驱动 bean 的配置详细信息。<br> *   `mappedName` - 用于指定会话 bean 的 JNDI 名称。<br> *   `description` - 用于提供会话 bean 的描述。 |
| 4 | `javax.ejb EJB` | 用于指定或将依赖项作为 EJB 实例注入到另一个 EJB 中。**属性** <br> *   `name` - 用于指定名称，该名称将用于在环境中定位引用的 bean。<br> *   `beanInterface` - 用于指定引用 bean 的接口类型。<br> *   `beanName` - 用于提供引用的 bean 的名称。<br> *   `mappedName` - 用于指定引用 bean 的 JNDI 名称。<br> *   `description` - 用于提供引用 bean 的描述。 |
| 5 | `javax.ejb Local` | 用于指定会话 bean 的本地接口。该本地接口说明会话 bean 的业务方法（可以是无状态的或有状态的）。该接口用于向本地客户端公开业务方法，这些客户端与 EJB 在同一部署/应用程序中运行。**属性** <br> *   `value` - 用于将本地接口列表指定为接口数组。 |
| 6 | `javax.ejb Remote` | 用于指定会话 bean 的远程接口。该远程接口说明会话 bean 的业务方法（可以是无状态的或有状态的）。该接口用于向远程客户端公开业务方法，这些客户端与 EJB 一样运行在不同的部署/应用程序中。**属性** <br> *   `value` - 用于将远程接口列表指定为接口数组。 |
| 7 | `javax.ejb ActivationConfigProperty` | 用于指定消息驱动 Bean 所需的属性。例如，端点、目的地、消息选择器等。该注释作为参数传递给 `javax.ejb.MessageDrivenBean` 注释的 `activationConfig` 属性。**属性** <br> *   `propertyName` - 属性的名称。<br> *   `propertyValue` - 属性的值。 |
| 8 | `javax.ejb PostActivate` | 用于指定EJB生命周期的回调方法。当 EJB 容器刚刚激活/重新激活 bean 实例时将调用此方法。该接口用于向本地客户端公开业务方法，这些客户端与 EJB 在同一部署/应用程序中运行。 |

```java
if (condVar > someVal) {console.log("xxx")}
```