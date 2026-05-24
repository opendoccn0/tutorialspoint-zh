# Lucene - 索引过程

* * *

索引过程是Lucene提供的核心功能之一。下图说明了索引过程和类的使用。IndexWriter是索引过程中最重要、最核心的组件。

![索引过程](img/0f061fddc2149a542f23665852244cdd.png)

我们将包含*字段**的文档添加到 IndexWriter，它使用**分析器*分析文档，然后根据需要*创建/打开/编辑索引，并将它们存储/更新到**Directory*中。*IndexWriter*用于更新或创建索引。它不用于读取索引。

 ***现在，我们将使用一个基本示例向您展示逐步的过程，以帮助您开始理解索引过程。

## 创建文档

*   创建一个从文本文件获取 lucene 文档的方法。

*   创建各种类型的字段，这些字段是键值对，其中包含键作为名称和值作为要索引的内容。

*   设置是否分析字段。在我们的例子中，仅要分析内容，因为它可以包含搜索操作中不需要的数据，例如 a、am、are、an 等。

*   将新创建的字段添加到文档对象并将其返回给调用者方法。

```
private Document getDocument(File file) throws IOException {
   Document document = new Document();

   //index file contents
   Field contentField = new Field(LuceneConstants.CONTENTS, 
      new FileReader(file));

   //index file name
   Field fileNameField = new Field(LuceneConstants.FILE_NAME,
      file.getName(),
      Field.Store.YES,Field.Index.NOT_ANALYZED);

   //index file path
   Field filePathField = new Field(LuceneConstants.FILE_PATH,
      file.getCanonicalPath(),
      Field.Store.YES,Field.Index.NOT_ANALYZED);

   document.add(contentField);
   document.add(fileNameField);
   document.add(filePathField);

   return document;
}   

```

## 创建一个索引写入器

IndexWriter 类充当核心组件，在索引过程中创建/更新索引。按照以下步骤创建 IndexWriter -

**步骤 1** - 创建 IndexWriter 对象。

**步骤 2** - 创建一个 Lucene 目录，该目录应指向要存储索引的位置。

**步骤 3** - 初始化使用索引目录创建的 IndexWriter 对象，这是一个具有版本信息和其他必需/可选参数的标准分析器。

```
private IndexWriter writer;

public Indexer(String indexDirectoryPath) throws IOException {
   //this directory will contain the indexes
   Directory indexDirectory = 
      FSDirectory.open(new File(indexDirectoryPath));

   //create the indexer
   writer = new IndexWriter(indexDirectory, 
      new StandardAnalyzer(Version.LUCENE_36),true,
      IndexWriter.MaxFieldLength.UNLIMITED);
}

```

## 开始索引过程

以下程序显示了如何启动索引过程 -

```
private void indexFile(File file) throws IOException {
   System.out.println("Indexing "+file.getCanonicalPath());
   Document document = getDocument(file);
   writer.addDocument(document);
}

```

## 应用示例

为了测试索引过程，我们需要创建一个 Lucene 应用程序测试。

| 步 | 描述 |
| 1 | *在com.tutorialspoint.lucene*包下创建一个名为*LuceneFirstApplication 的项目，如**Lucene - First Application 章节*中所述。您还可以使用本章中在*Lucene - 第一个应用程序*章节中创建的项目来了解索引过程。 |
| 2 | 按照*Lucene - 第一个应用程序*章节中的说明创建*LuceneConstants.java、TextFileFilter.java*和*Indexer.java*。其余文件保持不变。 |
| 3 | 如下所述创建*LuceneTester.java 。* |
| 4 | 清理并构建应用程序，以确保业务逻辑按照要求运行。 |

### LuceneConstants.java

此类用于提供在示例应用程序中使用的各种常量。

```
package com.tutorialspoint.lucene;

public class LuceneConstants {
   public static final String CONTENTS = "contents";
   public static final String FILE_NAME = "filename";
   public static final String FILE_PATH = "filepath";
   public static final int MAX_SEARCH = 10;
}

```

### 文本文件过滤器.java

此类用作**.txt**文件过滤器。

```
package com.tutorialspoint.lucene;

import java.io.File;
import java.io.FileFilter;

public class TextFileFilter implements FileFilter {

   @Override
   public boolean accept(File pathname) {
      return pathname.getName().toLowerCase().endsWith(".txt");
   }
}

```

### 索引器.java

此类用于对原始数据进行索引，以便我们可以使用 Lucene 库对其进行搜索。

```
package com.tutorialspoint.lucene;

import java.io.File;
import java.io.FileFilter;
import java.io.FileReader;
import java.io.IOException;

import org.apache.lucene.analysis.standard.StandardAnalyzer;
import org.apache.lucene.document.Document;
import org.apache.lucene.document.Field;
import org.apache.lucene.index.CorruptIndexException;
import org.apache.lucene.index.IndexWriter;
import org.apache.lucene.store.Directory;
import org.apache.lucene.store.FSDirectory;
import org.apache.lucene.util.Version;

public class Indexer {

   private IndexWriter writer;

   public Indexer(String indexDirectoryPath) throws IOException {
      //this directory will contain the indexes
      Directory indexDirectory = 
         FSDirectory.open(new File(indexDirectoryPath));

      //create the indexer
      writer = new IndexWriter(indexDirectory, 
         new StandardAnalyzer(Version.LUCENE_36),true,
         IndexWriter.MaxFieldLength.UNLIMITED);
   }

   public void close() throws CorruptIndexException, IOException {
      writer.close();
   }

   private Document getDocument(File file) throws IOException {
      Document document = new Document();

      //index file contents
      Field contentField = new Field(LuceneConstants.CONTENTS, 
         new FileReader(file));

      //index file name
      Field fileNameField = new Field(LuceneConstants.FILE_NAME,
         file.getName(),
         Field.Store.YES,Field.Index.NOT_ANALYZED);

      //index file path
      Field filePathField = new Field(LuceneConstants.FILE_PATH,
         file.getCanonicalPath(),
         Field.Store.YES,Field.Index.NOT_ANALYZED);

      document.add(contentField);
      document.add(fileNameField);
      document.add(filePathField);

      return document;
   }   

   private void indexFile(File file) throws IOException {
      System.out.println("Indexing "+file.getCanonicalPath());
      Document document = getDocument(file);
      writer.addDocument(document);
   }

   public int createIndex(String dataDirPath, FileFilter filter) 
      throws IOException {
      //get all files in the data directory
      File[] files = new File(dataDirPath).listFiles();

      for (File file : files) {
         if(!file.isDirectory()
            && !file.isHidden()
            && file.exists()
            && file.canRead()
            && filter.accept(file)
         ){
            indexFile(file);
         }
      }
      return writer.numDocs();
   }
}

```

### LuceneTester.java

该类用于测试Lucene库的索引能力。

```
package com.tutorialspoint.lucene;

import java.io.IOException;

public class LuceneTester {

   String indexDir = "E:\\Lucene\\Index";
   String dataDir = "E:\\Lucene\\Data";
   Indexer indexer;

   public static void main(String[] args) {
      LuceneTester tester;
      try {
         tester = new LuceneTester();
         tester.createIndex();
      } catch (IOException e) {
         e.printStackTrace();
      } 
   }

   private void createIndex() throws IOException {
      indexer = new Indexer(indexDir);
      int numIndexed;
      long startTime = System.currentTimeMillis();	
      numIndexed = indexer.createIndex(dataDir, new TextFileFilter());
      long endTime = System.currentTimeMillis();
      indexer.close();
      System.out.println(numIndexed+" File indexed, time taken: "
         +(endTime-startTime)+" ms");		
   }
}

```

## 数据和索引目录创建

我们使用了从 record1.txt 到 record10.txt 的 10 个文本文件，其中包含学生的姓名和其他详细信息，并将它们放在目录**E:\Lucene\Data 中。** [测试数据](/lucene/data.zip)。索引目录路径应创建为**E:\Lucene\Index**。运行该程序后，您可以看到在该文件夹中创建的索引文件列表。

## 运行程序

完成源、原始数据、数据目录和索引目录的创建后，您可以继续编译并运行程序。为此，请保持 LuceneTester.Java 文件选项卡处于活动状态，并使用Eclipse IDE 中提供的**“运行”选项或使用****Ctrl + F11**编译并运行**LuceneTester**应用程序。如果您的应用程序成功运行，它将在 Eclipse IDE 的控制台中打印以下消息 -

```
Indexing E:\Lucene\Data\record1.txt
Indexing E:\Lucene\Data\record10.txt
Indexing E:\Lucene\Data\record2.txt
Indexing E:\Lucene\Data\record3.txt
Indexing E:\Lucene\Data\record4.txt
Indexing E:\Lucene\Data\record5.txt
Indexing E:\Lucene\Data\record6.txt
Indexing E:\Lucene\Data\record7.txt
Indexing E:\Lucene\Data\record8.txt
Indexing E:\Lucene\Data\record9.txt
10 File indexed, time taken: 109 ms

```

成功运行程序后，您的**索引目录中将包含以下内容 -**

![Lucene索引目录](img/562e2e4b01b5fc24eb6c1c19b2a36075.png)***