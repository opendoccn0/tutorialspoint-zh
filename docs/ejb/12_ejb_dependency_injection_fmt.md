# EJB - 依赖注入

EJB 3.0 规范提供了注释，可以将其应用于字段或 setter 方法以注入依赖项。EJB 容器使用全局 JNDI 注册表来定位依赖项。EJB 3.0 中使用以下注释进行依赖项注入。

*   `@EJB` - 用于注入其他 EJB 引用。
*   `@Resource` - 用于注入数据源或单例服务，如 `sessionContext`、`timerService` 等。

## 使用 `@EJB` 的步骤

`@EJB` 可以按以下方式在字段或方法上使用：

```java
public class LibraryMessageBean implements MessageListener {
   //dependency injection on field.
   @EJB
   LibraryPersistentBeanRemote libraryBean;
   ...
}
public class LibraryMessageBean implements MessageListener {

   LibraryPersistentBeanRemote libraryBean;

   //dependency injection on method.
   @EJB(beanName="com.tutorialspoint.stateless.LibraryPersistentBean")
   public void setLibraryPersistentBean(
   LibraryPersistentBeanRemote libraryBean)
   {
      this.libraryBean = libraryBean;
   }
   ...
}
```

## 使用 `@Resource` 的步骤

`@Resource` 通常用于注入 EJB 容器提供的单例。

```java
public class LibraryMessageBean implements MessageListener {
   @Resource
   private MessageDrivenContext mdctx;
   ...
}
```

## 应用示例

让我们创建一个测试 EJB 应用程序来测试 EJB 中的依赖注入服务。

| 步 | 描述 |
| --- | --- |
| 1 | 按照 *EJB - 创建应用程序* 一章中的说明，在 `com.tutorialspoint.timer` 包下创建一个名为 `EjbComponent` 的项目。 |
| 2 | 使用 *EJB - 消息驱动 Bean* 章节中创建的 Bean。保持其余文件不变。 |
| 3 | 清理并构建应用程序，以确保业务逻辑按照要求运行。 |
| 4 | 最后，将应用程序以 jar 文件的形式部署在 JBoss 应用服务器上。如果 JBoss 应用服务器尚未启动，它将自动启动。 |
| 5 | 现在创建 EJB 客户端，这是一个基于控制台的应用程序，其方式与 *EJB - 创建应用程序* 一章中 **创建客户端以访问 EJB** 主题下所述的方式相同。 |

### EJB 组件（EJB 模块）

#### `LibraryMessageBean.java`

```java
package com.tuturialspoint.messagebean;

import com.tutorialspoint.entity.Book;
import com.tutorialspoint.stateless.LibraryPersistentBeanRemote;
import javax.annotation.Resource;
import javax.ejb.ActivationConfigProperty;
import javax.ejb.EJB;
import javax.ejb.MessageDriven;
import javax.ejb.MessageDrivenContext;
import javax.jms.JMSException;
import javax.jms.Message;
import javax.jms.MessageListener;
import javax.jms.ObjectMessage;

@MessageDriven(
   name = "BookMessageHandler",
   activationConfig = {
      @ActivationConfigProperty( propertyName = "destinationType",
                                 propertyValue = "javax.jms.Queue"),
      @ActivationConfigProperty( propertyName = "destination",
                                 propertyValue ="/queue/BookQueue")
   }
)
public class LibraryMessageBean implements MessageListener {

   @Resource
   private MessageDrivenContext mdctx;

   @EJB
   LibraryPersistentBeanRemote libraryBean;

   public LibraryMessageBean() {
   }

   public void onMessage(Message message) {
      ObjectMessage objectMessage = null;
      try {
         objectMessage = (ObjectMessage) message;
         Book book = (Book) objectMessage.getObject();
         libraryBean.addBook(book);

      }catch (JMSException ex) {
         mdctx.setRollbackOnly();
      }
   }
}
```

### EJBTester（EJB 客户端）

#### `EJBTester.java`

```java
package com.tutorialspoint.test;

import com.tutorialspoint.entity.Book;
import com.tutorialspoint.stateless.LibraryPersistentBeanRemote;
import java.io.BufferedReader;
import java.io.FileInputStream;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.List;
import java.util.Properties;
import javax.jms.ObjectMessage;
import javax.jms.Queue;
import javax.jms.QueueConnection;
import javax.jms.QueueConnectionFactory;
import javax.jms.QueueSender;
import javax.jms.QueueSession;
import javax.naming.InitialContext;
import javax.naming.NamingException;

public class EJBTester {

   BufferedReader brConsoleReader = null;
   Properties props;
   InitialContext ctx;
   {
      props = new Properties();
      try {
         props.load(new FileInputStream("jndi.properties"));
      } catch (IOException ex) {
         ex.printStackTrace();
      }
      try {
         ctx = new InitialContext(props);
      } catch (NamingException ex) {
         ex.printStackTrace();
      }
      brConsoleReader =
      new BufferedReader(new InputStreamReader(System.in));
   }

   public static void main(String[] args) {

      EJBTester ejbTester = new EJBTester();

      ejbTester.testMessageBeanEjb();
   }

   private void showGUI() {
      System.out.println("**********************");
      System.out.println("Welcome to Book Store");
      System.out.println("**********************");
      System.out.print("Options \n1. Add Book\n2. Exit \nEnter Choice: ");
   }

   private void testMessageBeanEjb() {

      try {
         int choice = 1;
         Queue queue = (Queue) ctx.lookup("/queue/BookQueue");
         QueueConnectionFactory factory =
         (QueueConnectionFactory) ctx.lookup("ConnectionFactory");
         QueueConnection connection =  factory.createQueueConnection();
         QueueSession session = connection.createQueueSession(
         false, QueueSession.AUTO_ACKNOWLEDGE);
         QueueSender sender = session.createSender(queue);

         while (choice != 2) {
            String bookName;
            showGUI();
            String strChoice = brConsoleReader.readLine();
            choice = Integer.parseInt(strChoice);
            if (choice == 1) {
               System.out.print("Enter book name: ");
               bookName = brConsoleReader.readLine();
               Book book = new Book();
               book.setName(bookName);
               ObjectMessage objectMessage =
               session.createObjectMessage(book);
               sender.send(objectMessage);
            } else if (choice == 2) {
               break;
            }
         }

         LibraryPersistentBeanRemote libraryBean =
         (LibraryPersistentBeanRemote)
		 ctx.lookup("LibraryPersistentBean/remote");

         List<Book> booksList = libraryBean.getBooks();

         System.out.println("Book(s) entered so far: "
         + booksList.size());
         int i = 0;
         for (Book book:booksList) {
            System.out.println((i+1)+". " + book.getName());
            i++;
         }
      } catch (Exception e) {
         System.out.println(e.getMessage());
         e.printStackTrace();
      }finally {
         try {
            if(brConsoleReader !=null) {
               brConsoleReader.close();
            }
         } catch (IOException ex) {
            System.out.println(ex.getMessage());
         }
      }
   }
}
```

`EJBTester` 执行以下任务：

*   从 `jndi.properties` 加载属性并初始化 `InitialContext` 对象。
*   在 `testStatefulEjb()` 方法中，使用名称 `"/queue/BookQueue"` 进行 JNDI 查找，以获取 JBoss 中可用队列的引用。然后使用队列会话创建发送者。
*   然后，向用户显示图书馆商店用户界面，并要求他/她输入选择。
*   如果用户输入 1，系统会询问书名，发送者将书名发送到队列。当 JBoss 容器在队列中接收到此消息时，它会调用消息驱动 Bean 的 `onMessage` 方法。然后，我们的消息驱动 Bean 使用有状态会话 Bean `addBook()` 方法保存书籍。Session Bean 通过 `EntityManager` 调用将书籍保存在数据库中。
*   如果用户输入 2，则使用名称 `"LibraryStatefulSessionBean/remote"` 进行另一次 JNDI 查找，以再次获取远程业务对象（有状态 EJB）并完成书籍列表。

## 运行客户端访问 EJB

在项目资源管理器中找到 `EJBTester.java`。右键单击 `EJBTester` 类并选择 **运行文件**。

在 Netbeans 控制台中验证以下输出。

```
run:
**********************
Welcome to Book Store
**********************
Options
1. Add Book
2. Exit
Enter Choice: 1
Enter book name: Learn EJB
**********************
Welcome to Book Store
**********************
Options
1. Add Book
2. Exit
Enter Choice: 2
Book(s) entered so far: 2
1. learn java
1. learn EJB
BUILD SUCCESSFUL (total time: 15 seconds)
```

上面显示的输出表明我们的消息驱动 Bean 正在接收消息并将书籍存储在持久存储中，并且从数据库中检索书籍。

我们的消息驱动 Bean 使用 `LibraryPersistentBean`，使用 `@EJB` 注释注入其中，并且在出现异常时，`MessageDrivenContext` 对象用于回滚事务。