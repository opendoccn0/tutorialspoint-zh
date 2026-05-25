# Python 区块链 - 添加创世块

* * *

向区块链添加区块涉及将创建的区块追加到我们的**TPCoins**列表中。

```
TPCoins.append (block0)

```

请注意，与系统中的其他块不同，创世块仅包含一笔由 TPCoins 系统发起者发起的交易。**现在，您将通过调用我们的全局函数dump_blockchain**来转储区块链的内容-

```
dump_blockchain(TPCoins)

```

当您执行此函数时，您将看到以下输出 -

```
Number of blocks in the chain: 1
block # 0
sender: Genesis
-----
recipient:
30819f300d06092a864886f70d010101050003818d0030818902818100ed272b52ccb539
e2cd779c6cc10ed1dfadf5d97c6ab6de90ed0372b2655626fb79f62d0e01081c163b0864
cc68d426bbe9438e8566303bb77414d4bfcaa3468ab7febac099294de10273a816f7047d
4087b4bafa11f141544d48e2f10b842cab91faf33153900c7bf6c08c9e47a7df8aa7e60d
c9e0798fb2ba3484bbdad2e4430203010001
-----
value: 500.0
-----
time: 2019-01-14 16:18:02.042739
-----
--------------
=====================================

```

至此，区块链系统就可以使用了。我们现在将通过为感兴趣的客户提供挖矿功能来使他们成为矿工。