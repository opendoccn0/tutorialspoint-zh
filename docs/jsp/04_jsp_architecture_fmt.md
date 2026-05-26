# JSP-架构

Web服务器需要JSP引擎，即处理JSP页面的容器。JSP容器负责拦截JSP页面的请求。本教程利用Apache内置的JSP容器来支持JSP页面开发。

JSP容器与Web服务器一起提供JSP所需的运行时环境和其他服务。它知道如何理解JSP中的特殊元素。

下图显示了JSP容器和JSP文件在Web应用程序中的位置。

![JSP架构](img/2d8892e11db79f52c791e89954991922.png)

## JSP处理

以下步骤解释了Web服务器如何使用JSP创建网页：

*   与普通页面一样，您的浏览器会向Web服务器发送HTTP请求。
*   Web服务器识别出该HTTP请求是针对JSP页面的，并将其转发到JSP引擎。这是通过使用以`.jsp`而不是`.html`结尾的URL或JSP页面来完成的。
*   JSP引擎从磁盘加载JSP页面并将其转换为servlet内容。这种转换非常简单，其中所有模板文本都转换为`println( )`语句，所有JSP元素都转换为Java代码。这段代码实现了页面相应的动态Behave。
*   JSP引擎将Servlet编译为可执行类，并将原始请求转发给Servlet引擎。
*   Web服务器的一部分（称为servlet引擎）加载Servlet类并执行它。在执行期间，Servlet会生成HTML格式的输出。Servlet引擎在HTTP响应中进一步将输出传递到Web服务器。
*   Web服务器将HTTP响应以静态HTML内容转发到您的浏览器。
*   最后，Web浏览器处理HTTP响应中动态生成的HTML页面，就像处理静态页面一样。

所有上述步骤都可以在下图中看到：

![JSP处理](img/74977042ff5adce723055bc693bf8703.png)

通常，JSP引擎会检查JSP文件的servlet是否已存在以及JSP上的修改日期是否早于servlet。如果JSP比其生成的servlet旧，则JSP容器假定JSP没有更改，并且生成的servlet仍然与JSP的内容匹配。这使得该过程比其他脚本语言（例如PHP）更高效，因此速度更快。

因此，在某种程度上，JSP页面实际上只是编写servlet的另一种方法，而无需成为Java编程高手。除了转换阶段之外，JSP页面的处理方式与常规servlet完全相同。