# Hadoop - 流媒体

Hadoop 流是 Hadoop 发行版附带的实用程序。该实用程序允许您使用任何可执行文件或脚本作为映射器和/或化简器来创建和运行映射/化简作业。

## 使用 Python 的示例

对于 Hadoop 流，我们正在考虑字数统计问题。Hadoop 中的任何作业都必须有两个阶段：`mapper` 和 `reducer`。我们已经用Python脚本编写了`mapper`和`reducer`的代码，以便在Hadoop下运行它。也可以用 Perl 和 Ruby 编写相同的内容。

### 映射器阶段代码

```
!/usr/bin/python

import sys

# Input takes from standard input for myline in sys.stdin: 
   # Remove whitespace either side 
   myline = myline.strip() 

   # Break the line into words 
   words = myline.split() 

   # Iterate the words list
   for myword in words:
      # Write the results to standard output 
      print '%s\t%s' % (myword, 1)
```

确保该文件具有执行权限（`chmod +x /home/expert/hadoop-1.2.1/mapper.py`）。

### 减速机相代码

```
#!/usr/bin/python

from operator import itemgetter 
import sys 

current_word = ""
current_count = 0 
word = "" 

# Input takes from standard input for myline in sys.stdin: 
   # Remove whitespace either side 
   myline = myline.strip() 

   # Split the input we got from mapper.py word, 
   count = myline.split('\t', 1) 

   # Convert count variable to integer 
   try: 
      count = int(count) 

   except ValueError: 
      # Count was not a number, so silently ignore this line continue

   if current_word == word: 
   current_count += count 
   else: 
      if current_word: 
         # Write result to standard output print '%s\t%s' % (current_word, current_count) 

      current_count = count
      current_word = word

# Do not forget to output the last word if needed! 
if current_word == word: 
   print '%s\t%s' % (current_word, current_count)
```

将`mapper`和`reducer`代码保存在Hadoop主目录的`mapper.py`和`reducer.py`中。确保这些文件具有执行权限（`chmod +x mapper.py` 和 `chmod +x reducer.py`）。由于 python 对缩进敏感，因此可以从下面的链接下载相同的代码。

## WordCount程序的执行

```
$ $HADOOP_HOME/bin/hadoop jar contrib/streaming/hadoop-streaming-1.2.1.jar \
   -input input_dirs \ 
   -output output_dir \ 
   -mapper <path/mapper.py \ 
   -reducer <path/reducer.py
```

其中“\”用于续行，以保证清晰的可读性。

### 例如，

```
./bin/hadoop jar contrib/streaming/hadoop-streaming-1.2.1.jar -input myinput -output myoutput -mapper /home/expert/hadoop-1.2.1/mapper.py -reducer /home/expert/hadoop-1.2.1/reducer.py
```

## 流媒体如何运作

在上面的例子中，`mapper`和`reducer`都是python脚本，它们从标准输入读取输入并将输出发送到标准输出。该实用程序将创建一个 Map/Reduce 作业，将作业提交到适当的集群，并监视作业的进度直至其完成。

当为映射器指定脚本时，每个映射器任务都会在初始化映射器时将脚本作为单独的进程启动。当映射器任务运行时，它将其输入转换为行并将这些行提供给进程的标准输入 (`STDIN`)。同时，映射器从进程的标准输出（`STDOUT`）收集面向行的输出，并将每一行转换为键/值对，该键/值对被收集为映射器的输出。默认情况下，第一个制表符之前的行的前缀是键，该行的其余部分（不包括制表符）将是值。如果该行中没有制表符，则整行被视为键，值为空。但是，这可以根据需要进行定制。

当为`reducer`指定脚本时，每个`reducer`任务都会将脚本作为单独的进程启动，然后`reducer`被初始化。当减速器任务运行时，它将其输入键/值对转换为行，并将这些行提供给进程的标准输入 (`STDIN`)。同时，`reducer`从进程的标准输出（`STDOUT`）收集面向行的输出，将每一行转换为键/值对，作为`reducer`的输出收集。默认情况下，第一个制表符之前的行的前缀是键，该行的其余部分（不包括制表符）是值。但是，这可以根据具体要求进行定制。

## 重要命令

| 参数 | 选项 | 描述 |
| - | - | - |
| `-input`目录/文件名 | 必需的 | 映射器的输入位置。 |
| `-output`目录名称 | 必需的 | 减速机的输出位置。 |
| `-mapper` 可执行文件或脚本或 `JavaClassName` | 必需的 | 映射器可执行文件。 |
| `-reducer` 可执行文件或脚本或 `JavaClassName` | 必需的 | 减速器可执行。 |
| `-file` 文件名 | 选修的 | 使映射器、缩减器或组合器在计算节点上本地可执行。 |
| `-inputformat` `Java类名` | 选修的 | 您提供的类应返回 `Text` 类的键/值对。如果未指定，则默认使用 `TextInputFormat`。 |
| `-outputformat` `Java类名` | 选修的 | 您提供的类应该采用 `Text` 类的键/值对。如果未指定，则使用 `TextOutputformat` 作为默认值。 |
| `-partitioner` `Java类名` | 选修的 | 确定键发送到哪个reduce的类。 |
| `-combiner` `StreamingCommand` 或 `JavaClassName` | 选修的 | 用于地图输出的组合器可执行文件。 |
| `-cmdenv` 名称=值 | 选修的 | 将环境变量传递给流命令。 |
| `-输入阅读器` | 选修的 | 为了向后兼容：指定记录读取器类（而不是输入格式类）。 |
| `-详细` | 选修的 | 详细输出。 |
| `-惰性输出` | 选修的 | 延迟创建输出。例如，如果输出格式基于 `FileOutputFormat`，则仅在第一次调用 `output.collect`（或 `Context.write`）时创建输出文件。 |
| `-numReduceTasks` | 选修的 | 指定减速器的数量。 |
| `-mapdebug` | 选修的 | 地图任务失败时调用的脚本。 |
| `-减少调试` | 选修的 | 当reduce任务失败时调用的脚本。 |