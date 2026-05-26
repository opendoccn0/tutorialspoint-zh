# Python - 过滤重复单词

很多时候，我们只需要分析文本中文件中存在的唯一单词。因此，我们需要从文本中消除重复的单词。这是通过使用`nltk`中提供的单词标记化和设置函数来实现的。

## 不保留订单

在下面的示例中，我们首先将句子标记为单词。然后我们应用`set()`函数来创建唯一元素的无序集合。结果具有未排序的独特单词。

```python
import nltk
word_data = "The Sky is blue also the ocean is blue also Rainbow has a blue colour."

# First Word tokenization
nltk_tokens = nltk.word_tokenize(word_data)

# Applying Set
no_order = list(set(nltk_tokens))

print no_order
```

当我们运行上面的程序时，我们得到以下输出 -

```python
['blue', 'Rainbow', 'is', 'Sky', 'colour', 'ocean', 'also', 'a', '.', 'The', 'has', 'the']
```

## 维持订单

为了在删除重复项后获得单词但仍保留句子中单词的顺序，我们读取单词并通过附加将其添加到列表中。

```python
import nltk
word_data = "The Sky is blue also the ocean is blue also Rainbow has a blue colour." 
# First Word tokenization
nltk_tokens = nltk.word_tokenize(word_data)

ordered_tokens = set()
result = []
for word in nltk_tokens:
    if word not in ordered_tokens:
        ordered_tokens.add(word)
        result.append(word)

print result
```

当我们运行上面的程序时，我们得到以下输出 -

```python
['The', 'Sky', 'is', 'blue', 'also', 'the', 'ocean', 'Rainbow', 'has', 'a', 'colour', '.']
```