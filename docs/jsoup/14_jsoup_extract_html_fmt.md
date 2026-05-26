# jsoup - 提取 HTML

---

以下示例将展示在将 HTML 字符串解析为 `Document` 对象后如何使用方法来获取内部 html 和外部 html。

## 句法

```
Document document = Jsoup.parse(html);
Element link = document.select("a").first();         

System.out.println("Outer HTML: " + link.outerHtml());
System.out.println("Inner HTML: " + link.html());

```

在哪里

*   `document` - 文档对象代表 HTML DOM。
*   `Jsoup` - 解析给定 HTML 字符串的主类。
*   `html` - HTML 字符串。
*   `link` - `Element` 对象代表代表锚标记的 html 节点元素。
*   `link.outerHtml()` - `externalHtml()` 方法检索元素完整的 html。
*   `link.html()` - `html()` 方法检索元素内部 html。

## 描述

`Element` 对象代表一个 dom 元素，并提供各种方法来获取 dom 元素的 html。

## 例子

使用您选择的任何编辑器在 `C:/> jsoup` 中创建以下 java 程序。

*JsoupTester.java*

```
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.nodes.Element;

public class JsoupTester {
   public static void main(String[] args) {

      String html = "<html><head><title>Sample Title</title></head>"
         + "<body>"
         + "<p>Sample Content</p>"
         + "<div id='sampleDiv'><a href='www.google.com'>Google</a>"
         + "<h3><a>Sample</a><h3>"
         +"</div>"
         +"</body></html>";
      Document document = Jsoup.parse(html);

      //a with href
      Element link = document.select("a").first();         

      System.out.println("Outer HTML: " + link.outerHtml());
      System.out.println("Inner HTML: " + link.html());
   }
}

```

## 验证结果

### 编译

使用`javac`编译器编译该类，如下所示：

```
C:\jsoup>javac JsoupTester.java

```

### 运行

现在运行 `JsoupTester` 查看结果。

```
C:\jsoup>java JsoupTester

```

### 查看结果

```
Outer HTML: <a href="www.google.com">Google</a>
Inner HTML: Google

```