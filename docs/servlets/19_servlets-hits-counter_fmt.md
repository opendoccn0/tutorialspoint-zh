# Servlet - 点击计数器

---

## 网页点击计数器

很多时候，您可能有兴趣了解网站特定页面上的总点击次数。使用 servlet 来计算这些点击非常简单，因为 servlet 的生命周期是由它运行的容器控制的。

以下是实现基于 Servlet 生命周期的简单页面点击计数器的步骤 -

*   在`init()`方法中初始化全局变量。
*   每次调用`doGet()`或`doPost()`方法时都会增加全局变量。
*   如果需要，您可以使用数据库表来存储`destroy()`方法中全局变量的值。当 servlet 下次初始化时，可以在`init()`方法中读取该值。此步骤是可选的。
*   如果您只想计算会话中的唯一页面点击次数，则可以使用`isNew()`方法来检查该会话中是否已点击相同页面。此步骤是可选的。
*   您可以显示全局计数器的值，以显示您网站上的总点击次数。此步骤也是可选的。

这里我假设 Web 容器不会重新启动。如果重新启动或 servlet 被破坏，则命中计数器将被重置。

### 例子

这个例子展示了如何实现一个简单的页面点击计数器 -

```java
import java.io.*;
import java.sql.Date;
import java.util.*;
import javax.servlet.*;
import javax.servlet.http.*;

public class PageHitCounter extends HttpServlet {

    private int hitCount;

    public void init() {
        // Reset hit counter.
        hitCount = 0;
    }

    public void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        // Set response content type
        response.setContentType("text/html");

        // This method executes whenever the servlet is hit
        // increment hitCount
        hitCount++;
        PrintWriter out = response.getWriter();
        String title = "Total Number of Hits";
        String docType = "<!doctype html public \"-//w3c//dtd html 4.0 " + "transitional//en\">\n";

        out.println(docType +
                "<html>\n" +
                "<head><title>" + title + "</title></head>\n" +
                "<body bgcolor = \"#f0f0f0\">\n" +
                "<h1 align = \"center\">" + title + "</h1>\n" +
                "<h2 align = \"center\">" + hitCount + "</h2>\n" +
                "</body>" +
                "</html>"
        );
    }

    public void destroy() {
        // This is optional step but if you like you
        // can write hitCount value in your database.
    }
}
```

现在让我们编译上面的 servlet 并在`web.xml`中创建以下条目

```xml
<servlet>
   <servlet-name>PageHitCounter</servlet-name>
   <servlet-class>PageHitCounter</servlet-class>
</servlet>

<servlet-mapping>
   <servlet-name>PageHitCounter</servlet-name>
   <url-pattern>/PageHitCounter</url-pattern>
</servlet-mapping>
```

现在使用 URL `http://localhost:8080/PageHitCounter` 调用此 servlet。每次刷新此页面时，计数器都会增加一，并显示以下结果 -

```
Total Number of Hits

Hit Counter for a Website:
```

很多时候，您可能有兴趣了解整个网站的点击总数。这在 Servlet 中也非常简单，我们可以使用过滤器来实现。

以下是实现基于过滤器生命周期的简单网站点击计数器所需采取的步骤 -

*   在过滤器的`init()`方法中初始化全局变量。
*   每次调用`doFilter`方法时增加全局变量。
*   如果需要，您可以使用数据库表来存储过滤器的`destroy()`方法中全局变量的值。当过滤器下次初始化时，可以在`init()`方法中读取该值。此步骤是可选的。

这里我假设 Web 容器不会重新启动。如果重新启动或 servlet 被破坏，则命中计数器将被重置。

### 例子

这个例子展示了如何实现一个简单的网站点击计数器 -

```java
// Import required java libraries
import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;
import java.util.*;

public class SiteHitCounter implements Filter {

    private int hitCount;

    public void init(FilterConfig config) throws ServletException {
        // Reset hit counter.
        hitCount = 0;
    }

    public void doFilter(ServletRequest request, ServletResponse response, FilterChain chain)
            throws java.io.IOException, ServletException {

        // increase counter by one
        hitCount++;

        // Print the counter.
        System.out.println("Site visits count :" + hitCount);

        // Pass request back down the filter chain
        chain.doFilter(request, response);
    }

    public void destroy() {
        // This is optional step but if you like you
        // can write hitCount value in your database.
    }
}
```

现在让我们编译上面的 servlet 并在`web.xml`中创建以下条目

```xml
<filter>
   <filter-name>SiteHitCounter</filter-name>
   <filter-class>SiteHitCounter</filter-class>
</filter>

<filter-mapping>
   <filter-name>SiteHitCounter</filter-name>
   <url-pattern>/*</url-pattern>
</filter-mapping>
```

现在调用任何 URL，例如 URL `http://localhost:8080/`。每次任何页面被点击时，计数器都会增加一，并且会在日志中显示以下消息 -

```
Site visits count : 1
Site visits count : 2
Site visits count : 3
Site visits count : 4
Site visits count : 5
..................
```