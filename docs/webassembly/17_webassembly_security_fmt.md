# WebAssembly - 安全

---

根据 WebAssembly.org 的官方网站（`https://webassembly.org/docs/security/`），WebAssembly 在安全方面的主要目标如下：

WebAssembly 的安全模型有两个重要目标：

*   保护用户免受错误或恶意模块的侵害。
*   在第一个目标的约束范围内，为开发人员提供用于开发安全应用程序的有用原语和缓解措施。

编译后的代码（即来自 C/C++/Rust 的 WASM）不会直接在浏览器内执行，而是使用 `Javascript API`。`WASM` 代码是沙盒化的，即通过 `Javascript API` 包装器执行，浏览器使用该 API 与 `WASM` 对话。

下面是在浏览器中使用 `.wasm` 文件的示例。

示例 - `C 程序`

```c
#include<stdio.h> 
int square(int n) { 
   return n*n; 
}
```

我们将利用 `WASM` 浏览器来获取 wasm 代码 -![WASM 浏览器的使用](img/3a57b8ae757349150e160eff43ff5c97.png)

下载 `WASM` 代码并使用它来测试 `api`。

### 例子

```javascript
<script type="text/javascript"> 
   const importObj = {
      module: {}
   }; 
   fetch("findsquare.wasm")      
      .then(bytes => bytes.arrayBuffer())          
      .then(module => WebAssembly.instantiate(module,importObj))                 
      .then(finalcode => {
         console.log(finalcode); 
         console.log(finalcode.instance.exports.square(25)); 
      }); 
</script>
```

### 输出

您将得到以下输出 -![导出对象](img/9dcab1db05854d303073ce9591c2e6b3.png)

导出对象具有对要调用的函数的引用。要调用函数 `square`，您必须按如下方式执行 -

```javascript
console.log(finalcode.instance.exports.square(25));
```

## WASM 编译代码的问题

以下是 `WASM` 编译代码的问题：

*   在将代码编译为 `wasm` 时，很难检查是否插入了任何恶意代码。目前没有可用的工具来验证代码。
*   `Wasm` 很难分析，并且有错误或恶意的代码可以在浏览器中轻松执行。