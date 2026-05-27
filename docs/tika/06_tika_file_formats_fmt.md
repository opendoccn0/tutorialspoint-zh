# TIKA - 文件格式

## Tika 支持的文件格式

下表显示了 Tika 支持的文件格式。

| 文件格式 | 解析器类 | 说明 |
| :--- | :--- | :--- |
| XML | `org.apache.tika.parser.xml` | XML解析器 |
| 超文本标记语言 | `org.apache.tika.parser.html` | 使用`Tagsoup`库的`Html`解析器 |
| MS-Office 复合文档 (Ole2 至 2007, Ooxml 2007 及以后) | `org.apache.tika.parser.microsoft`<br>`org.apache.tika.parser.microsoft.ooxml` | 使用`Apache Poi`库的`Office`解析器(`ole2`)、`OOXML` 解析器 (`ooxml`) |
| OpenDocument 格式 (openoffice) | `org.apache.tika.parser.odf` | `OpenOffice`解析器 |
| 便携式文档格式(PDF) | `org.apache.tika.parser.pdf` | 使用`Apache PdfBox`库的`PDF`解析器 |
| 电子出版物格式（数字图书） | `org.apache.tika.parser.epub` | `Epub`解析器 |
| 富文本格式 | `org.apache.tika.parser.rtf` | `RTF`解析器 |
| 压缩和打包格式 | `org.apache.tika.parser.pkg` | 使用通用压缩库的`PackageParser`和`CompressorParser`及其子类 |
| 文本格式 | `org.apache.tika.parser.txt` | `TXT`解析器 |
| Feed 和聚合格式 | `org.apache.tika.parser.feed` | `Feed`解析器 |
| 音频格式 | `org.apache.tika.parser.audio`<br>`org.apache.tika.parser.mp3` | `AudioParser`、`MidiParser`、`Mp3-parser`（用于 mp3） |
| 图像格式 | `org.apache.tika.parser.jpeg` | `JpegParser`（用于 jpeg 图像） |
| 视频格式 | `org.apache.tika.parser.mp4`<br>`org.apache.tika.parser.video` | `Mp4parser`、`FlvParser`（该解析器内部使用简单算法来解析 flash 视频格式） |
| Java 类文件和 JAR 文件 | `org.apache.tika.parser.asm` | `ClassParser`、`CompressorParser` |
| Mbox格式（电子邮件） | `org.apache.tika.parser.mbox` | `MboxParser` |
| CAD 格式 | `org.apache.tika.parser.dwg` | `DWG`解析器 |
| 字体格式 | `org.apache.tika.parser.font` | `TrueType`解析器 |
| 可执行程序和库 | `org.apache.tika.parser.executable` | `ExecutableParser` |