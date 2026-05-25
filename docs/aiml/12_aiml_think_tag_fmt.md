# AIML - ``标签

* * *

``标签在 AIML 中用于存储变量而不通知用户。

## 句法

使用 `` 标签存储值

```
 
   <set name = "variable-name"> variable-value </set>
```

例如，考虑以下对话。

```
Human: My name is Mahesh
Robot: Hello!
Human: Byeee
Robot: Hi Mahesh Thanks for the conversation!
```

## 例子

在`C > ab > bots > test > aiml`目录中创建`think.aiml`，并在`C > ab > bots > test > aimlif`目录中创建`think.aiml.csv`。

### 思考目标

```
<?xml version = "1.0" encoding = "UTF-8"?>
<aiml version = "1.0.1" encoding = "UTF-8"?>
   <category>
      <pattern>My name is *</pattern>
      <template>
         Hello!`<set name = "username"> <star/></set>`
      </template>  
   </category>  

   <category>
      <pattern>Byeee</pattern>
      <template>
         Hi `<get name = "username"/>` Thanks for the conversation!
      </template>  
   </category>  

</aiml>
```

### think.aiml.csv

```
0,My name is *,*,*, Hello! `<set name = "username"> <star/></set>`,think.aiml
0,Byeee,*,*, Hi `<get name = "username"/>` Thanks for the conversation!,think.aiml
```

### 执行程序

打开命令提示符。转到`C > ab >`并输入以下命令：

```
java -cp lib/Ab.jar Main bot = test action = chat trace = false
```

### 验证结果

您将看到以下输出：

```
Human: My name is Mahesh
Robot: Hello!
Human: Byeee
Robot: Hi Mahesh Thanks for the conversation!
```