# HTML - 属性参考

有一些 HTML 属性是标准的并且与所有 HTML 标记相关联。此处列出了这些属性并附有简要说明。

## 全局属性

在 `base`、`head`、`html`、`meta`、`param`、`script`、`style` 和 `title` 元素中无效。

| 属性 | HTML-5 | 描述 |
| --- | --- | --- |
| `accesskey` |  | 指定要代替键盘使用的元素的快捷键。 |
| `class` |  | 元素的类别 |
| `contenteditable` | 是的 | 用于指定元素是否可编辑的布尔属性。 |
| `contextmenu` | 是的 | 指定元素的上下文菜单。 |
| `data-*` | 是的 | 用于存储与元素关联的自定义数据。 |
| `draggable` | 是的 | 布尔属性指定元素是否可以拖动。 |
| `dropzone` | 是的 | 指定拖动的数据在放置时是否被复制、移动或链接。 |
| `hidden` | 是的 | 指定元素是否可见。 |
| `id` |  | 元素的唯一 ID |
| `spellcheck` | 是的 | 指定元素是否必须进行拼写或语法检查。 |
| `style` |  | 内联样式定义 |
| `tabindex` |  | 指定元素的 Tab 键顺序。 |
| `title` |  | 要在工具提示中显示的文本 |
| `translate` | 是的 | 布尔属性指定是否应翻译元素的内容 |

## 语言属性

`lang` 属性指示所包含内容所使用的语言。使用 ISO 标准语言缩写来标识语言，例如 `fr` 代表 `法语`，`en` 代表 `英语`，等等。

RFC 1766 (`http://www.ietf.org/rfc/rfc1766.txt`) 描述了这些代码及其格式。

在 `base`、`br`、`frame`、`frameset`、`hr`、`iframe`、`param` 和 `script` 元素中无效。

| 属性 | 价值 | 描述 |
| --- | --- | --- |
| `dir` | `ltr` &#124; `rtl` | 设置文本方向 |
| `lang` | 语言代码 | 设置语言代码 |

```
if (condVar > someVal) {console.log("xxx")}
```