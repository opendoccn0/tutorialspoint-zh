# Apache POI PPT - 合并

您可以使用`XMLSlideShow`类的`importContent()`方法合并多个演示文稿。下面给出的是合并两个演示文稿的完整程序 -

```java
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;

import org.apache.poi.xslf.usermodel.XMLSlideShow;
import org.apache.poi.xslf.usermodel.XSLFSlide;

public class MergingMultiplePresentations {

    public static void main(String args[]) throws IOException {

        //creating empty presentation
        XMLSlideShow ppt = new XMLSlideShow();

        //taking the two presentations that are to be merged
        String file1 = "presentation1.pptx";
        String file2 = "presentation2.pptx";
        String[] inputs = {file1, file2};

        for(String arg : inputs){

            FileInputStream inputstream = new FileInputStream(arg);
            XMLSlideShow src = new XMLSlideShow(inputstream);

            for(XSLFSlide srcSlide : src.getSlides()) {

                //merging the contents
                ppt.createSlide().importContent(srcSlide);
            }
        }

        String file3 = "combinedpresentation.pptx";

        //creating the file object
        FileOutputStream out = new FileOutputStream(file3);

        // saving the changes to a file
        ppt.write(out);
        System.out.println("Merging done successfully");
        out.close();
    }
}
```

将上述代码保存为`MergingMultiplePresentations.java`，然后从命令提示符编译并执行它，如下所示 -

```bash
$javac MergingMultiplePresentations.java
$java MergingMultiplePresentations
```

它将编译并执行以生成以下输出 -

```
Merging done successfully
```

以下快照显示了第一个演示文稿 -

![演示1](img/6e1771f9dab4c02cb6133c5fcf04ecdb.png)

以下快照显示了第二个演示 -

![演示2](img/8df1068ea0cfc08dd0de814b5bbb38ec.png)

下面给出的是合并两张幻灯片后程序的输出。在这里您可以看到先前幻灯片的内容合并在一起。

![组合演示](img/07e6114ce60b0512e7a2885b96b47683.png)