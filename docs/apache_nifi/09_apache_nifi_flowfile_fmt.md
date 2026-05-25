# Apache NiFi - FlowFile

流文件是 Apache NiFi 中的基本处理实体。它包含数据内容和属性，NiFi处理器使用这些内容和属性来处理数据。文件内容通常包含从源系统获取的数据。Apache NiFi `FlowFile` 最常见的属性是 -

![流文件](`img/487fde5cde44b4edffcb77e295c07e28.png`)

## 通用唯一标识符

这代表通用唯一标识符，它是 NiFi 生成的 `FlowFile` 的唯一标识。

## 文件名

该属性包含该 `FlowFile` 的文件名，并且不应包含任何目录结构。

## 文件大小

它包含 Apache NiFi `FlowFile` 的大小。

## MIME 类型

它指定此 `FlowFile` 的 `MIME` 类型。

## 路径

该属性包含 `FlowFile` 所属文件的相对路径，不包含文件名。