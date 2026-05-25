# Python 取证 - 索引

* * *

**索引**实际上使调查人员能够全面查看文件并从中收集潜在的证据。证据可以包含在文件、磁盘映像、内存快照或网络跟踪中。

**索引有助于减少关键字搜索**等耗时任务的时间。取证调查还涉及交互式搜索阶段，其中索引用于快速定位关键字。

索引还有助于在排序列表中列出关键字。

## 例子

以下示例展示了如何在 Python 中使用**索引**。

```
aList = [123, 'sample', 'zara', 'indexing'];

print "Index for sample : ", aList.index('sample')
print "Index for indexing : ", aList.index('indexing')

str1 = "This is sample message for forensic investigation indexing";
str2 = "sample";

print "Index of the character keyword found is " 
print str1.index(str2)

```

上面的脚本将产生以下输出。

![索引输出](img/395a4da2f0b77d2a8f00413f8eea0da9.png)