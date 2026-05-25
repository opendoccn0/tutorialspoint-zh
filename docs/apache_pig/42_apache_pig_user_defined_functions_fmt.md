# Apache Pig - 用户定义函数

除了内置函数之外，Apache Pig 还提供对用户定义函数（`UDF`）的广泛支持。使用这些 `UDF`，我们可以定义我们自己的函数并使用它们。`UDF` 支持六种编程语言，即 `Java`、`Jython`、`Python`、`JavaScript`、`Ruby` 和 `Groovy`。

对于编写 `UDF`，`Java` 提供了完整的支持，而所有其余语言则提供了有限的支持。使用 `Java`，您可以编写涉及处理所有部分的 `UDF`，例如数据加载/存储、列转换和聚合。由于 Apache Pig 是用 `Java` 编写的，因此与其他语言相比，使用 `Java` 语言编写的 `UDF` 工作效率更高。

在 Apache Pig 中，我们还有一个名为 `Piggybank` 的 `UDF` `Java` 存储库。使用 `Piggybank`，我们可以访问其他用户编写的 `Java` `UDF`，并贡献我们自己的 `UDF`。

## Java 中 UDF 的类型

在使用 `Java` 编写 `UDF` 时，我们可以创建和使用以下三种类型的函数 -

*   **过滤器函数** - 过滤器函数用作过滤器语句中的条件。这些函数接受 `Pig` 值作为输入并返回布尔值。
*   **Eval 函数** - `Eval` 函数在 `FOREACH-GENERATE` 语句中使用。这些函数接受 `Pig` 值作为输入并返回 `Pig` 结果。
*   **代数函数** - 代数函数作用于 `FOREACH-GENERATE` 语句中的内袋。这些函数用于在内包上执行完整的 `MapReduce` 操作。

## 使用 Java 编写 UDF

要使用 `Java` 编写 `UDF`，我们必须集成 jar 文件 `Pig-0.15.0.jar`。在本节中，我们将讨论如何使用 `Eclipse` 编写示例 `UDF`。在继续之前，请确保您的系统中已安装 `Eclipse` 和 `Maven`。

按照下面给出的步骤编写 `UDF` 函数 -

1.  打开 `Eclipse` 并创建一个新项目（例如 `myproject`）。
2.  将新创建的项目转换为 `Maven` 项目。
3.  将以下内容复制到 `pom.xml` 中。此文件包含 Apache Pig 和 `Hadoop` 核心 jar 文件的 `Maven` 依赖项。

```xml
<project xmlns = "http://maven.apache.org/POM/4.0.0"
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://maven.apache.org/POM/4.0.0http://maven.apache .org/xsd/maven-4.0.0.xsd"> 

   <modelVersion>4.0.0</modelVersion> 
   <groupId>Pig_Udf</groupId> 
   <artifactId>Pig_Udf</artifactId> 
   <version>0.0.1-SNAPSHOT</version>

   <build>    
      <sourceDirectory>src</sourceDirectory>    
      <plugins>      
         <plugin>        
            <artifactId>maven-compiler-plugin</artifactId>        
            <version>3.3</version>        
            <configuration>          
               <source>1.7</source>          
               <target>1.7</target>        
            </configuration>      
         </plugin>    
      </plugins>  
   </build>

   <dependencies> 

      <dependency>            
         <groupId>org.apache.pig</groupId>            
         <artifactId>pig</artifactId>            
         <version>0.15.0</version>     
      </dependency> 

      <dependency>        
         <groupId>org.apache.hadoop</groupId>            
         <artifactId>hadoop-core</artifactId>            
         <version>0.20.2</version>     
      </dependency> 

   </dependencies>  

</project>
```

4.  保存文件并刷新它。在 `Maven 依赖项` 部分，您可以找到下载的 jar 文件。
5.  创建一个名为 `Sample_Eval` 的新类文件，并将以下内容复制到其中。

```java
import java.io.IOException; 
import org.apache.pig.EvalFunc; 
import org.apache.pig.data.Tuple; 

import java.io.IOException; 
import org.apache.pig.EvalFunc; 
import org.apache.pig.data.Tuple;

public class Sample_Eval extends EvalFunc<String>{ 

   public String exec(Tuple input) throws IOException {   
      if (input == null || input.size() == 0)      
      return null;      
      String str = (String)input.get(0);      
      return str.toUpperCase();  
   } 
}
```

在编写 `UDF` 时，必须继承 `EvalFunc` 类并提供 `exec()` 函数的实现。在此函数中，编写了 `UDF` 所需的代码。在上面的示例中，我们返回了将给定列的内容转换为大写的代码。

6.  编译类没有错误后，右键单击 `Sample_Eval.java` 文件。它给你一个菜单。选择 `导出`，如下图所示。

![选择导出](img/f1879b7778d25610ae8333577918af35.png)

7.  单击 `导出` 后，您将看到以下窗口。单击 `JAR 文件`。

![单击导出](img/8ec46e173e5aef5456552ee79f9a77ba.png)

8.  单击 `“下一步>”` 按钮继续操作。您将看到另一个窗口，您需要在本地文件系统中输入路径，您需要在其中存储 jar 文件。

![罐子出口](img/fcafe185a6957d848f7c95a749565deb.png)

9.  最后单击 `完成` 按钮。在指定的文件夹中，将创建一个 Jar 文件 `sample_udf.jar`。该 jar 文件包含用 `Java` 编写的 `UDF`。

## 使用 UDF

编写 `UDF` 并生成 Jar 文件后，请按照以下步骤操作 -

### 第1步：注册Jar文件

编写 `UDF`（用 `Java`）后，我们必须使用 `Register` 运算符注册包含 `UDF` 的 Jar 文件。通过注册 Jar 文件，用户可以向 Apache Pig 告知 `UDF` 的位置。

**句法**

下面给出的是 `Register` 运算符的语法。

```sql
REGISTER path; 
```

**例子**

作为示例，让我们注册本章前面创建的 `sample_udf.jar`。

以本地模式启动 Apache Pig 并注册 jar 文件 `sample_udf.jar`，如下所示。

```bash
$cd PIG_HOME/bin 
$./pig –x local 

REGISTER '/$PIG_HOME/sample_udf.jar'
```

**注意** - 假设 Jar 文件位于路径 - `/$PIG_HOME/sample_udf.jar`

### 第 2 步：定义别名

注册 `UDF` 后，我们可以使用 `Define` 运算符为其定义别名。

**句法**

下面给出的是 `Define` 运算符的语法。

```sql
DEFINE alias {function | [`command` [input] [output] [ship] [cache] [stderr] ] }; 
```

**例子**

定义 `sample_eval` 的别名，如下所示。

```sql
DEFINE sample_eval sample_eval();
```

### 第 3 步：使用 UDF

定义别名后，您可以像内置函数一样使用 `UDF`。假设 `HDFS /Pig_Data/` 目录中有一个名为 `emp_data` 的文件，其内容如下。

```text
001,Robin,22,newyork
002,BOB,23,Kolkata
003,Maya,23,Tokyo
004,Sara,25,London 
005,David,23,Bhuwaneshwar 
006,Maggy,22,Chennai
007,Robert,22,newyork
008,Syam,23,Kolkata
009,Mary,25,Tokyo
010,Saran,25,London 
011,Stacy,25,Bhuwaneshwar 
012,Kelly,22,Chennai
```

假设我们已将此文件加载到 `Pig` 中，如下所示。

```sql
grunt> emp_data = LOAD 'hdfs://localhost:9000/pig_data/emp1.txt' USING PigStorage(',')
   as (id:int, name:chararray, age:int, city:chararray);
```

现在让我们使用 `UDF Sample_eval` 将员工姓名转换为大写。

```sql
grunt> Upper_case = FOREACH emp_data GENERATE sample_eval(name);
```

验证关系 `Upper_case` 的内容，如下所示。

```sql
grunt> Dump Upper_case;

(ROBIN)
(BOB)
(MAYA)
(SARA)
(DAVID)
(MAGGY)
(ROBERT)
(SYAM)
(MARY)
(SARAN)
(STACY)
(KELLY)
```