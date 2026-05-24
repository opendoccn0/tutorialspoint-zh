# jsoup - 使用选择器语法

* * *

以下示例将展示将 HTML 字符串解析为 Document 对象后选择器方法的使用。jsoup 支持类似于 CSS 选择器的选择器。

## 句法

```
Document document = Jsoup.parse(html);
Element sampleDiv = document.getElementById("sampleDiv");
Elements links = sampleDiv.getElementsByTag("a");

```

在哪里

*   **document** - 文档对象代表 HTML DOM。

*   **Jsoup** - 解析给定 HTML 字符串的主类。

*   **html** - HTML 字符串。

*   **SampleDiv** - Element 对象表示由 id“sampleDiv”标识的 html 节点元素。

*   **links** - Elements 对象表示由标签“a”标识的多个节点元素。

## 描述

document.select(expression) 方法解析给定的 CSS 选择器表达式以选择 html dom 元素。

## 例子

使用您选择的任何编辑器在 C:/> jsoup 中创建以下 java 程序。

*JsoupTester.java*

```
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.nodes.Element;
import org.jsoup.select.Elements;

public class JsoupTester {
   public static void main(String[] args) {

      String html = "<html><head><title>Sample Title</title></head>"
         + "<body>"
         + "<p>Sample Content</p>"
         + "<div id='sampleDiv'><a href='www.google.com'>Google</a>"
         + "<h3><a>Sample</a><h3>"
         +"</div>"
         + "<div id='imageDiv' class='header'><img name='google' src='google.png' />"
         + "<img name='yahoo' src='yahoo.jpg' />"
         +"</div>"
         +"</body></html>";
      Document document = Jsoup.parse(html);

      //a with href
      Elements links = document.select("a[href]");

      for (Element link : links) {
         System.out.println("Href: " + link.attr("href"));
         System.out.println("Text: " + link.text());
      }

      // img with src ending .png
      Elements pngs = document.select("img[src$=.png]");

      for (Element png : pngs) {
         System.out.println("Name: " + png.attr("name"));
      }

      // div with class=header
      Element headerDiv = document.select("div.header").first();
      System.out.println("Id: " + headerDiv.id());

      // direct a after h3
      Elements sampleLinks = document.select("h3 > a"); 

      for (Element link : sampleLinks) {
         System.out.println("Text: " + link.text());
      }
   }
}

```

## 验证结果

**使用javac**编译器编译该类，如下所示：

```
C:\jsoup>javac JsoupTester.java

```

现在运行 JsoupTester 查看结果。

```
C:\jsoup>java JsoupTester

```

查看结果。

```
Href: www.google.com
Text: Google
Name: google
Id: imageDiv
Text: Sample

```