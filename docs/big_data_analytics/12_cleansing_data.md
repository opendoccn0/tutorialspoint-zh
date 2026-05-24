# 大数据分析——清理数据

* * *

收集数据后，我们通常会拥有具有不同特征的多种数据源。最直接的步骤是使这些数据源同质化并继续开发我们的数据产品。但是，这取决于数据的类型。我们应该问自己，将数据同质化是否可行。

也许数据来源完全不同，如果来源同质化，信息损失会很大。在这种情况下，我们可以考虑替代方案。一个数据源可以帮助我构建回归模型，而另一个数据源可以帮助我构建分类模型吗？是否有可能利用异质性对我们有利，而不是仅仅丢失信息？做出这些决定使分析变得有趣且具有挑战性。

就评论而言，每个数据源都可以有一种语言。同样，我们有两个选择 -

*   **同质化**- 它涉及将不同的语言翻译成我们拥有更多数据的语言。翻译服务的质量是可以接受的，但如果我们想用API翻译大量的数据，成本会很高。有一些软件工具可用于此任务，但成本也很高。

*   **异构化**- 是否有可能为每种语言开发一个解决方案？由于检测语料库的语言很简单，我们可以为每种语言开发一个推荐器。这将涉及根据可用语言数量调整每个推荐器的更多工作，但如果我们有几种可用语言，这绝对是一个可行的选择。

## 推特迷你项目

在本例中，我们需要首先清理非结构化数据，然后将其转换为数据矩阵，以便对其应用主题建模。一般来说，当从 Twitter 获取数据时，有几个我们不感兴趣的字符，至少在数据清理过程的第一阶段是这样。

例如，在获取推文后，我们得到这些奇怪的字符：“<ed><U+00A0><U+00BD><ed><U+00B8><U+008B>”。这些可能是表情符号，因此为了清理数据，我们将使用以下脚本删除它们。此代码也可在 bda/part1/collect_data/cleaning_data.R 文件中找到。

```
rm(list = ls(all = TRUE)); gc() # Clears the global environment
source('collect_data_twitter.R')
# Some tweets
head(df$text)

[1] "I’m not a big fan of turkey but baked Mac &
cheese <ed><U+00A0><U+00BD><ed><U+00B8><U+008B>"
[2] "@Jayoh30 Like no special sauce on a big mac. HOW"
### We are interested in the text - Let’s clean it!

# We first convert the encoding of the text from latin1 to ASCII
df$text <- sapply(df$text,function(row) iconv(row, "latin1", "ASCII", sub = ""))

# Create a function to clean tweets
clean.text <- function(tx) {
  tx <- gsub("htt.{1,20}", " ", tx, ignore.case = TRUE)
  tx = gsub("[^#[:^punct:]]|@|RT", " ", tx, perl = TRUE, ignore.case = TRUE)
  tx = gsub("[[:digit:]]", " ", tx, ignore.case = TRUE)
  tx = gsub(" {1,}", " ", tx, ignore.case = TRUE)
  tx = gsub("^\\s+|\\s+$", " ", tx, ignore.case = TRUE)
  return(tx)
}  

clean_tweets <- lapply(df$text, clean.text)

# Cleaned tweets
head(clean_tweets)
[1] " WeNeedFeminlsm MAC s new make up line features men woc and big girls "
[1] " TravelsPhoto What Happens To Your Body One Hour After A Big Mac "

```

数据清理迷你项目的最后一步是清理文本，我们可以将其转换为矩阵并应用算法。**根据clean_tweets**向量中存储的文本，我们可以轻松地将其转换为词袋矩阵并应用无监督学习算法。