# SIP - 标头

标头是 SIP 消息的一个组成部分，用于传达有关消息的信息。它被构造为一系列标头字段。

大多数情况下，SIP 标头字段遵循与 HTTP 标头字段相同的规则。标头字段定义为`Header: field`，其中 `Header` 用于表示标头字段名称，`field` 是包含信息的标记集合。每个字段由字段名、后跟冒号（“:”）和字段值组成（即，`字段名:字段值`）。

## SIP 接头 - 紧凑型

许多常见的 SIP 标头字段具有紧凑的形式，其中标头字段名称由单个小写字符表示。下面给出一些例子 -

| 标头       | 紧凑型 |
| :--------- | :----- |
| To         | t      |
| Via        | v      |
| Call-ID    | i      |
| Contact    | m      |
| From       | f      |
| Subject    | s      |
| Content-Length | l  |

## SIP 标头格式

下图显示了典型 SIP 标头的结构。

![SIP 标头格式](img/a98082d6fc78a5986c23c9a15bdbeed9.png)

标头根据其在 SIP 中的用途分类如下：

*   [请求和响应](/session_initiation_protocol/request_and_response_header_fields.htm)
*   [仅请求](/session_initiation_protocol/request_only_header.htm)
*   [仅回复](/session_initiation_protocol/response_only_header.htm)
*   [邮件正文](/session_initiation_protocol/message_body_header.htm)