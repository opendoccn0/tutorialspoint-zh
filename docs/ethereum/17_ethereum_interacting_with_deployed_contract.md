# 以太坊 - 与已部署的合约交互

* * *

现在，您已准备好与已部署的合约进行交互。返回 MyEtherWallet 桌面并单击“与合约交互”选项卡，如下面的屏幕截图所示 -

![与合约交互](img/f3c91f4975c25d7f941d8eaf811c5a49.png)

将之前复制的合约地址粘贴到**“合约地址”**字段中。您还需要将合约的**“ABI / JSON Interface”**粘贴到上面的屏幕上。

要获取**ABI**，请转到**Remix**窗口并单击**ABI**按钮，如下面的屏幕截图所示。

![ABI按钮](img/c624076b711828b5e4e5671de2b4064a.png)

ABI / JSON 接口将被复制到剪贴板。将其粘贴到您最喜欢的编辑器中以检查生成的界面，如下所示 -

```
ABI / JSON Interface
[
   {
      "constant": false,
      "inputs": [
         {
            "name": "newDeposit",
            "type": "uint256"
         }
      ],
      "name": "send",
      "outputs": [],
      "payable": false,
      "stateMutability": "nonpayable",
      "type": "function"
   },
   {
      "inputs": [
         {
            "name": "initialAmount",
            "type": "uint256"
         },
         {
            "name": "initialValue",
            "type": "uint256"
         }
      ],
      "payable": false,
      "stateMutability": "nonpayable",
      "type": "constructor"
   },
   {
      "constant": true,
      "inputs": [],
      "name": "getAmount",
      "outputs": [
         {
            "name": "",
            "type": "uint256"
         }
      ],
      "payable": false,
      "stateMutability": "view",
      "type": "function"
   },
   {
      "constant": true,
      "inputs": [],
      "name": "getBalance",
      "outputs": [
         {
            "name": "",
            "type": "uint256"
         }
      ],
      "payable": false,
      "stateMutability": "view",
      "type": "function"
   }
]

```

将此 JSON 粘贴到**MyEtherWallet**界面后，您会注意到 JSON 界面下方的 ACCESS 按钮现已激活，如下所示 -

![我的以太币钱包](img/0e4b5d532b3194d1e2b5a030aad5eec4.png)

单击**“访问”**按钮以访问合同。

单击**“访问”**按钮后，合约地址和功能选择下拉列表将出现在屏幕上，就像在 Remix 编辑器中一样。这如下面的屏幕截图所示 -

![访问按钮](img/48dba4b4162b07a24747ba53293712ea.png)

您可以像 Remix 部署一样检查合约的各种功能。请注意，该联系人现在已部署在外部 Ganache 区块链上。检查**getAmount**函数；您将得到 Amount 值 0，并且 getBalance**将**显示余额 1000。

现在尝试寄一些钱。它将向您显示一个用于输入金额的**文本编辑控件。**当您编写合约时，会使用一些“gas”，并且会要求您在将交易写入区块链之前确认交易。交易将在短时间内执行，具体取决于您在 Ganache 服务器上设置的挖掘时间。之后，您可以重新检查合约的**值**和**金额字段，以验证这些字段是否确实被修改。**

您现在可以检查 Ganache 桌面以查看迄今为止已执行的事务。示例输出如下所示 -

![样本输出](img/14e2e4eb5977faacd8861a75b9e81cf2.png)

到目前为止，您既是合约创建者又是合约执行者。这没有多大意义，因为您希望其他人使用您的合同。为此，我们将为 Ganache 区块链创建另一个客户端，并从新创建的 2 号账户向 1 号账户的合约创建者发送一些资金。