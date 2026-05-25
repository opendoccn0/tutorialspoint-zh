# Apache Flink - Creating a Flink Application

## 创建项目

In this chapter, we will learn how to create a Flink application.

Open Eclipse IDE, click on New Project and Select Java Project.

![Create Flink Application](img/a85ffc5adf6ebeae5e4aae07bc8019c5.png)

Give Project Name and click on Finish.

![Create Flink Application2](img/96da8d4d588a06038a86c969c2be12ed.png)

Now, click on Finish as shown in the following screenshot.

![Create Flink Application3](img/92c9223451444a6b98f7f08d21b19bec.png)

Now, right-click on `src` and go to New >> Class.

![Create Flink Application4](img/d274252eed5ef3e692f156b9bed76100.png)

Give a class name and click on Finish.

![Create Flink Application5](img/4d7abee7fece0bfb041a20972f34a622.png)

## 添加代码

Copy and paste the below code in the Editor.

```java
import org.apache.flink.api.common.functions.FlatMapFunction;
import org.apache.flink.api.java.DataSet;
import org.apache.flink.api.java.ExecutionEnvironment;
import org.apache.flink.api.java.tuple.Tuple2;
import org.apache.flink.api.java.utils.ParameterTool;
import org.apache.flink.util.Collector;
public class WordCount {

// *************************************************************************
   // PROGRAM
   // *************************************************************************
   public static void main(String[] args) throws Exception {
      final ParameterTool params = ParameterTool.fromArgs(args);
      // set up the execution environment
      final ExecutionEnvironment env = ExecutionEnvironment.getExecutionEnvironment();
      // make parameters available in the web interface
      env.getConfig().setGlobalJobParameters(params);
      // get input data
      DataSet<String> text = env.readTextFile(params.get("input"));
      DataSet<Tuple2<String, Integer>> counts =
      // split up the lines in pairs (2-tuples) containing: (word,1)
      text.flatMap(new Tokenizer())
      // group by the tuple field "0" and sum up tuple field "1"
      .groupBy(0)
      .sum(1);
      // emit result
      if (params.has("output")) {
         counts.writeAsCsv(params.get("output"), "\n", " ");
         // execute program
         env.execute("WordCount Example");
      } else {
         System.out.println("Printing result to stdout. Use --output to specify output path.");
         counts.print();
      }
   }

// *************************************************************************
   // USER FUNCTIONS
// *************************************************************************
   public static final class Tokenizer implements FlatMapFunction<String, Tuple2<String, Integer>> {
      public void flatMap(String value, Collector<Tuple2<String, Integer>> out) {
         // normalize and split the line
         String[] tokens = value.toLowerCase().split("\\W+");
         // emit the pairs
         for (String token : tokens) {
            if (token.length() > 0) {
               out.collect(new Tuple2<>(token, 1));
            }
         }
      }
   }
}
```

You will get many errors in the editor, because Flink libraries need to be added to this project.

![Flink libraries Added](img/6ccab8bd351b1fe29ee49af234f0797b.png)

## 配置构建路径

Right-click on the project >> Build Path >> Configure Build Path.

![Right click Project](img/9ed05da106ac3af8d343e9200f7d04db.png)

Select the Libraries tab and click on Add External JARs.

![Select Libraries](img/397fb18ad927c5b1fce8a3a18163fd1f.png)

Go to Flink's lib directory, select all the 4 libraries and click on OK.

![Flinks lib directory](img/00343d800ec980b3c5877ad7d531f89c.png)

Go to the Order and Export tab, select all the libraries and click on OK.

![Order and Export Tab](img/3959c860ddfe9a95873a21d3e48408cb.png)

You will see that the errors are no more there.

## 导出应用

Now, let us export this application. Right-click on the project and click on Export.

![Export this Application](img/adea4afc79e31e4b24361b93e3bebb8c.png)

Select JAR file and click Next.

![Select JAR file](img/bd9fbe0bfac2f8547d5357d8a42ec068.png)

Give a destination path and click on Next.

![destination path](img/9be3530c0c471479bdb45109bbe42994.png)

Click on Next.

![Click Next](img/6b0ff88d817d5554a487d9dba1603c0f.png)

Click on Browse, select the main class (`WordCount`) and click Finish.

![Click Finish](img/c190f5560012e7788b80fc761720e6a8.png)

**Note** − Click OK, in case you get any warning.

## 运行应用

Run the below command. It will further run the Flink application you just created.

```bash
./bin/flink run /home/ubuntu/wordcount.jar --input README.txt --output /home/ubuntu/output
```

![Get Warning](img/d1b3e820e0d1365ad6bd56a8d9e62505.png)