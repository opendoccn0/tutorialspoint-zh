# AIML - <随机> 标签

* * *

**<random>**标签用于获取随机响应。此标签使 AIML 能够对相同的输入做出不同的响应。<random> 标签与 <li> 标签一起使用。<li> 标签携带不同的响应，这些响应将随机传递给用户。

## 句法

```
<random>
   <li> pattern1 </li>
   <li> pattern2 </li>
   ...
   <li> patternN </li>
</random>

```

例如，考虑以下对话。

```
Human: Hi
Robot: Hello!
Human: Hi
Robot: Hi! Nice to meet you!

```

## 例子

**在C > ab > bots > test > aiml**目录中创建random.aiml 并在**C > ab > bots > test > aimlif**目录中创建 random.aiml.csv。

## 随机目标

```
<?xml version = "1.0" encoding = "UTF-8"?>
<aiml version = "1.0.1" encoding ="UTF-8"?>
   <category>
      <pattern>HI</pattern>

      <template>
         <random>
            <li> Hello! </li>
            <li> Hi! Nice to meet you! </li>
         </random>
      </template>

   <category>      
</aiml>

```

## 随机.aiml.csv

```
0,HI,*,*, <random><li> Hello! </li><li> Hi! Nice to meet you! </li></random>,random.aiml

```

## 执行程序

打开命令提示符。转到**C > ab >**并输入以下命令 -

```
java -cp lib/Ab.jar Main bot = test action = chat trace = false

```

## 验证结果

您将看到以下输出 -

```
Human: Hi
Robot: Hi! Nice to meet you!
Human: Hi
Robot: Hello!

```

这里，考虑到随机响应，响应可能会有所不同。