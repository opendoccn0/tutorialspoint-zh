# Java 正则表达式 - MatchResult 接口

* * *

## 介绍

java.util.regex.MatchResult接口表示匹配操作**的**结果。该接口包含用于确定与正则表达式匹配的结果的查询方法。通过 MatchResult 可以看到但不能修改匹配边界、组和组边界。

## 接口声明

**以下是java.util.regex.MatchResult**接口的声明-

```
public interface MatchResult

```

## 接口方法

| 先生编号 | 方法及说明 |
| 1 | [打算（）](/javaregex/javaregex_matchresult_end.htm)返回最后一个匹配字符之后的偏移量。 |
| 2 | [int 结束（int 组）](/javaregex/javaregex_matchresult_end1.htm)返回在本次匹配期间给定组捕获的子序列的最后一个字符之后的偏移量。 |
| 3 | [字符串组()](/javaregex/javaregex_matchresult_group.htm)返回与前一个匹配项匹配的输入子序列。 |
| 4 | [字符串组（int组）](/javaregex/javaregex_matchresult_group1.htm)返回给定组在上一次匹配操作期间捕获的输入子序列。 |
| 5 | [int 组计数()](/javaregex/javaregex_matchresult_groupcount.htm)返回此匹配结果模式中的捕获组的数量。 |
| 6 | [int 开始()](/javaregex/javaregex_matchresult_start.htm)返回匹配的开始索引。 |
| 7 | [int 开始（int 组）](/javaregex/javaregex_matchresult_start1.htm)返回给定组在本次匹配期间捕获的子序列的起始索引。 |