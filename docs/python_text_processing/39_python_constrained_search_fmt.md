# Python - 约束搜索

很多时候，在获得搜索结果后，我们需要对现有搜索结果的一部分进行更深入的搜索。例如，在给定的文本正文中，我们的目标是获取网址，并提取网址的不同部分，如协议、域名等。在这种情况下，我们需要借助用于划分的组函数根据指定的正则表达式将搜索结果分为不同的组。我们通过在可搜索部分周围使用括号分隔主要搜索结果（不包括我们想要匹配的固定单词）来创建这样的组表达式。

```python
import re
text = "The web address is https://www.tutorialspoint.com"

# Taking "://" and "." to separate the groups 
result = re.search('([\w.-]+)://([\w.-]+)\.([\w.-]+)', text)
if result :
    print "The main web Address: ",result.group()
    print "The protocol: ",result.group(1)
    print "The doman name: ",result.group(2) 
    print "The TLD: ",result.group(3)
```

当我们运行上面的程序时，我们得到以下输出 -

```text
The main web Address:  https://www.tutorialspoint.com
The protocol:  https
The doman name:  www.tutorialspoint
The TLD:  com
```