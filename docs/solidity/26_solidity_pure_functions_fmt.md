# Solidity - 纯函数

* * *

纯函数确保它们不会读取或修改状态。函数可以声明为`pure`。如果函数中存在以下语句，则视为读取状态，在这种情况下编译器将引发警告。
*   读取状态变量。
*   访问`地址(this).balance` 或 `<address>.balance`。
*   访问`block`、`tx`、`msg`的任意特殊变量（可以读取`msg.sig`和`msg.data`）。
*   调用任何未标记为 `pure` 的函数。
*   使用包含某些操作码的内联汇编。

如果发生错误，纯函数可以使用 `revert()` 和 `require()` 函数恢复潜在的状态更改。

请参阅下面使用视图函数的示例。

## 例子

```
pragma solidity ^0.5.0;

contract Test {
   function getResult() public pure returns(uint product, uint sum){
      uint a = 1; 
      uint b = 2;
      product = a * b;
      sum = a + b; 
   }
}

```

[使用Solidity First Application](/solidity/solidity_first_application.htm)章节中提供的步骤运行上述程序。

## 输出

```
0: uint256: product 2
1: uint256: sum 3

```