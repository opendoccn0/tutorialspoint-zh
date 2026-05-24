# jsoup - 解析字符串

* * *

以下示例将展示如何将 HTML 字符串解析为 Document 对象。

## 句法

```
Document document = Jsoup.parse(html);

```

在哪里

*   **document** - 文档对象代表 HTML DOM。

*   **Jsoup** - 解析给定 HTML 字符串的主类。

*   **html** - HTML 字符串。

## 描述

parse(String html) 方法将输入的 HTML 解析为新的 Document。该文档对象可用于遍历并获取 html dom 的详细信息。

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
         + "<body><p>Sample Content</p></body></html>";
      Document document = Jsoup.parse(html);
      System.out.println(document.title());
      Elements paragraphs = document.getElementsByTag("p");
      for (Element paragraph : paragraphs) {
            System.out.println(paragraph.text());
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
Sample Title
Sample Content

```