# Lucene - 第一个应用程序

* * *

在本章中，我们将学习使用 Lucene Framework 进行实际编程。[在开始使用 Lucene 框架编写第一个示例之前，您必须确保已按照Lucene - 环境设置](/lucene/lucene_environment.htm)教程中的说明正确设置 Lucene 环境。建议您具备 Eclipse IDE 的使用知识。

现在让我们继续编写一个简单的搜索应用程序，它将打印找到的搜索结果的数量。我们还将看到在此过程中创建的索引列表。

## 第 1 步 - 创建 Java 项目

第一步是使用 Eclipse IDE 创建一个简单的 Java 项目。按照选项“**文件”>“新建”->“项目”**，最后从向导列表中选择**“Java 项目向导”。**现在使用向导窗口将您的项目命名为**LuceneFirstApplication，如下所示 -**

![创建项目向导](img/7c9a8808daebd6c15ebb1d005527a65d.png)

成功创建项目后，您的**项目资源管理器**中将包含以下内容-

![Lucene 第一个应用程序目录](img/f01410116046429c10c02898cc04b993.png)

## 第 2 步 - 添加所需的库

现在让我们在项目中添加 Lucene 核心框架库。为此，右键单击您的项目名称**LuceneFirstApplication**，然后按照上下文菜单中提供的以下选项进行操作：**构建路径 -> 配置构建路径**以显示 Java 构建路径窗口，如下所示 -

![Java 构建路径](img/1f5f29b9a8427cfaa58143bda7e6a577.png)

现在使用**“库”选项卡下的****“添加外部 JAR”**按钮从 Lucene 安装目录添加以下核心 JAR -

 ***   lucene-core-3.6.2

## 第 3 步 - 创建源文件

**现在让我们在LuceneFirstApplication**项目下创建实际的源文件。首先我们需要创建一个名为**com.tutorialspoint.lucene 的包。**为此，请右键单击包资源管理器部分中的 src 并遵循选项：**新建 -> 包**。

**接下来我们将在com.tutorialspoint.lucene**包下创建**LuceneTester.java**和其他java类。

 **### LuceneConstants.java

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

此类用作**.txt 文件**过滤器。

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
      Field contentField = new Field(LuceneConstants.CONTENTS, new FileReader(file));
      //index file name
      Field fileNameField = new Field(LuceneConstants.FILE_NAME,
         file.getName(),Field.Store.YES,Field.Index.NOT_ANALYZED);
      //index file path
      Field filePathField = new Field(LuceneConstants.FILE_PATH,
         file.getCanonicalPath(),Field.Store.YES,Field.Index.NOT_ANALYZED);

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

### 搜索器.java

该类用于搜索Indexer创建的索引，以搜索请求的内容。

```
package com.tutorialspoint.lucene;

import java.io.File;
import java.io.IOException;

import org.apache.lucene.analysis.standard.StandardAnalyzer;
import org.apache.lucene.document.Document;
import org.apache.lucene.index.CorruptIndexException;
import org.apache.lucene.queryParser.ParseException;
import org.apache.lucene.queryParser.QueryParser;
import org.apache.lucene.search.IndexSearcher;
import org.apache.lucene.search.Query;
import org.apache.lucene.search.ScoreDoc;
import org.apache.lucene.search.TopDocs;
import org.apache.lucene.store.Directory;
import org.apache.lucene.store.FSDirectory;
import org.apache.lucene.util.Version;

public class Searcher {

   IndexSearcher indexSearcher;
   QueryParser queryParser;
   Query query;

   public Searcher(String indexDirectoryPath) 
      throws IOException {
      Directory indexDirectory = 
         FSDirectory.open(new File(indexDirectoryPath));
      indexSearcher = new IndexSearcher(indexDirectory);
      queryParser = new QueryParser(Version.LUCENE_36,
         LuceneConstants.CONTENTS,
         new StandardAnalyzer(Version.LUCENE_36));
   }

   public TopDocs search( String searchQuery) 
      throws IOException, ParseException {
      query = queryParser.parse(searchQuery);
      return indexSearcher.search(query, LuceneConstants.MAX_SEARCH);
   }

   public Document getDocument(ScoreDoc scoreDoc) 
      throws CorruptIndexException, IOException {
      return indexSearcher.doc(scoreDoc.doc);	
   }

   public void close() throws IOException {
      indexSearcher.close();
   }
}

```

### LuceneTester.java

该类用于测试lucene库的索引和搜索能力。

```
package com.tutorialspoint.lucene;

import java.io.IOException;

import org.apache.lucene.document.Document;
import org.apache.lucene.queryParser.ParseException;
import org.apache.lucene.search.ScoreDoc;
import org.apache.lucene.search.TopDocs;

public class LuceneTester {

   String indexDir = "E:\\Lucene\\Index";
   String dataDir = "E:\\Lucene\\Data";
   Indexer indexer;
   Searcher searcher;

   public static void main(String[] args) {
      LuceneTester tester;
      try {
         tester = new LuceneTester();
         tester.createIndex();
         tester.search("Mohan");
      } catch (IOException e) {
         e.printStackTrace();
      } catch (ParseException e) {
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

   private void search(String searchQuery) throws IOException, ParseException {
      searcher = new Searcher(indexDir);
      long startTime = System.currentTimeMillis();
      TopDocs hits = searcher.search(searchQuery);
      long endTime = System.currentTimeMillis();

      System.out.println(hits.totalHits +
         " documents found. Time :" + (endTime - startTime));
      for(ScoreDoc scoreDoc : hits.scoreDocs) {
         Document doc = searcher.getDocument(scoreDoc);
            System.out.println("File: "
            + doc.get(LuceneConstants.FILE_PATH));
      }
      searcher.close();
   }
}

```

## 第 4 步 - 创建数据和索引目录

我们使用了从 record1.txt 到 record10.txt 的 10 个文本文件，其中包含学生的姓名和其他详细信息，并将它们放在目录**E:\Lucene\Data**中。[测试数据](/lucene/data.zip)。索引目录路径应创建为**E:\Lucene\Index**。运行该程序后，您可以看到在该文件夹中创建的索引文件列表。

## 第 5 步 - 运行程序

完成源、原始数据、数据目录和索引目录的创建后，您就可以编译和运行程序了。为此，请保持**LuceneTester.Java**文件选项卡处于活动状态，并使用Eclipse IDE 中提供的**“运行”选项或使用****Ctrl + F11**编译并运行**LuceneTester**应用程序。如果应用程序成功运行，它将在 Eclipse IDE 的控制台中打印以下消息 -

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
1 documents found. Time :0
File: E:\Lucene\Data\record4.txt

```

成功运行程序后，您的**索引目录**中将包含以下内容-

![Lucene索引目录](img/562e2e4b01b5fc24eb6c1c19b2a36075.png)****