# Apache POI Word - 边框

在本章中，您将学习如何使用 Java 编程将边框应用于段落。

## 应用边框

以下代码用于在文档中应用边框 -

```java
import java.io.File;
import java.io.FileOutputStream;
import org.apache.poi.xwpf.usermodel.Borders;
import org.apache.poi.xwpf.usermodel.XWPFDocument;
import org.apache.poi.xwpf.usermodel.XWPFParagraph;
import org.apache.poi.xwpf.usermodel.XWPFRun;

public class ApplyingBorder {
    public static void main(String[] args) throws Exception {
        //Blank Document
        XWPFDocument document = new XWPFDocument();

        //Write the Document in file system
        FileOutputStream out = new FileOutputStream(new File("applyingborder.docx"));

        //create paragraph
        XWPFParagraph paragraph = document.createParagraph();

        //Set bottom border to paragraph
        paragraph.setBorderBottom(Borders.BASIC_BLACK_DASHES);

        //Set left border to paragraph
        paragraph.setBorderLeft(Borders.BASIC_BLACK_DASHES);

        //Set right border to paragraph
        paragraph.setBorderRight(Borders.BASIC_BLACK_DASHES);

        //Set top border to paragraph
        paragraph.setBorderTop(Borders.BASIC_BLACK_DASHES);

        XWPFRun run = paragraph.createRun();
        run.setText("At tutorialspoint.com, we strive hard to " +
                   "provide quality tutorials for self-learning " +
                   "purpose in the domains of Academics, Information " +
                   "Technology, Management and Computer Programming " +
                   "Languages.");

        document.write(out);
        out.close();
        System.out.println("applyingborder.docx written successully");
    }
}
```

将上述代码保存在名为`ApplyingBorder.java`的文件中，从命令提示符编译并执行它，如下所示 -

```bash
$javac ApplyingBorder.java
$java ApplyingBorder
```

如果您的系统配置了`POI`库，那么它将编译并执行以在当前目录中生成名为`applyingborder.docx`的Word文档，并显示以下输出 -

```
applyingborder.docx written successfully
```

`applyingborder.docx`文件如下所示 -

![边框段落](img/be41ca83a09ab6453f718cf92d6fb0e4.png)