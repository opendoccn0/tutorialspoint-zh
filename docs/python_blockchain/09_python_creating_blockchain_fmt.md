# Python 创建区块链

## 区块链存储结构

区块链包含一系列相互链接的区块。为了存储整个列表，我们将创建一个名为 `TPCoins` 的列表变量：

```python
TPCoins = []
```

## dump_blockchain 函数

我们还将编写一个名为 `dump_blockchain()` 的实用方法来转储整个区块链的内容。我们首先打印区块链的长度，以便我们知道区块链中当前存在多少个区块。

```python
def dump_blockchain (self):
   print ("Number of blocks in the chain: " + str(len (self)))
```

请注意，随着时间的推移，区块链中的区块数量将非常多，无法打印。因此，当您打印区块链的内容时，您可能必须决定要检查的范围。在下面的代码中，我们打印了整个区块链，因为我们不会在当前演示中添加太多块。

## 遍历区块链

为了迭代链，我们设置一个 `for` 循环，如下所示：

```python
for x in range (len(TPCoins)):
   block_temp = TPCoins[x]
```

每个引用的块都被复制到一个名为 `block_temp` 的临时变量。

我们打印块号作为每个块的标题。请注意，数字将从零开始，第一个块是编号为零的创世块。

```python
print ("block # " + str(x))
```

在每个块中，我们将三个交易的列表（创世块除外）存储在名为 `verified_transactions` 的变量中。我们在 `for` 循环中迭代此列表，对于每个检索到的项目，我们调用 `display_transaction()` 函数来显示交易详细信息。

```python
for transaction in block_temp.verified_transactions:
   display_transaction (transaction)
```

## 完整函数定义

整个函数定义如下所示：

```python
def dump_blockchain (self):
   print ("Number of blocks in the chain: " + str(len (self)))
   for x in range (len(TPCoins)):
      block_temp = TPCoins[x]
      print ("block # " + str(x))
      for transaction in block_temp.verified_transactions:
         display_transaction (transaction)
         print ('--------------')
      print ('=====================================')
```

请注意，这里我们在代码中的适当位置插入了分隔符，以划分其中的块和交易。

由于我们现在已经创建了一个用于存储块的区块链，因此我们的下一个任务是创建块并开始将其添加到区块链中。为此，我们将添加您在前面的步骤中创建的创世块。