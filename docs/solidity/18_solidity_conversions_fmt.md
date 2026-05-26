# 坚固性 - 转换

---

Solidity 允许隐式和显式转换。Solidity 编译器允许两种数据类型之间的隐式转换，前提是不可能进行隐式转换并且不会丢失信息。例如，`uint8` 可转换为 `uint16`，但 `int8` 可转换为 `uint256`，因为 `int8` 可以包含 `uint256` 不允许的负值。

## 显式转换

我们可以使用构造函数语法显式地将一种数据类型转换为另一种数据类型。

```
int8 y = -3;
uint x = uint(y);
//Now x = 0xfffff..fd == two complement representation of -3 in 256 bit format.
```

转换为较小的类型需要更高的位。

```
uint32 a = 0x12345678;
uint16 b = uint16(a); // b = 0x5678
```

转换为更高类型会在左侧添加填充位。

```
uint16 a = 0x1234;
uint32 b = uint32(a); // b = 0x00001234
```

转换为更小的字节需要更高阶的数据。

```
bytes2 a = 0x1234;
bytes1 b = bytes1(a); // b = 0x12
```

转换为较大字节时，会在右侧添加填充位。

```
bytes2 a = 0x1234;
bytes4 b = bytes4(a); // b = 0x12340000
```

仅当固定大小字节和 int 大小相同时，才可以在固定大小字节和 int 之间进行转换。

```
bytes2 a = 0x1234;
uint32 b = uint16(a); // b = 0x00001234
uint32 c = uint32(bytes4(a)); // c = 0x12340000
uint8 d = uint8(uint16(a)); // d = 0x34
uint8 e = uint8(bytes1(a)); // e = 0x12
```

如果不需要截断，则可以将十六进制数分配给任何整数类型。

```
uint8 a = 12; // no error
uint32 b = 1234; // no error
uint16 c = 0x123456; // error, as truncation required to 0x3456
```