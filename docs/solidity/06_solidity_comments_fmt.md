# Solidity - 评论

Solidity 支持 C 风格和 C++ 风格注释，因此 -

*   `//` 和行尾之间的任何文本都被视为注释，并被 Solidity 编译器忽略。
*   字符 `/*` 和 `*/` 之间的任何文本都被视为注释。这可能跨越多行。

## 例子

以下示例展示了如何在 Solidity 中使用注释。

```solidity
function getResult() public view returns(uint){
   // This is a comment. It is similar to comments in C++

/*
      * This is a multi-line comment in solidity
      * It is very similar to comments in C Programming
   */
   uint a = 1;
   uint b = 2;
   uint result = a + b;
   return result;
}
```