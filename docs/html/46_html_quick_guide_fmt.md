# HTML - Quick Guide

## HTML - Overview

HTML stands for **H**yper**t**ext **M**arkup **L**anguage, and it is the most widely used language to write Web Pages.

*   **Hypertext** refers to the way in which Web pages (HTML documents) are linked together. Thus, the link available on a webpage is called Hypertext.
*   As its name suggests, HTML is a **Markup Language** which means you use HTML to simply "mark-up" a text document with tags that tell a Web browser how to structure it to display.

Originally, HTML was developed with the intent of defining the structure of documents like headings, paragraphs, lists, and so forth to facilitate the sharing of scientific information between researchers.

Now, HTML is being widely used to format web pages with the help of different tags available in HTML language.

## HTML - Basic Tags

### Basic HTML Document

In its simplest form, following is an example of an HTML document −

[Live Demo](http://tpcg.io/tryL9g)
```
<!DOCTYPE html>
<html>
   <head>
      <title>This is document title</title>
   </head>
   <body>
      <h1>This is a heading</h1>
      <p>Document content goes here.....</p>
   </body>
</html>
```
[/html/src/basic_html_document.htm](/html/src/basic_html_document.htm)

### HTML Tags

As told earlier, HTML is a markup language and makes use of various tags to format the content. These tags are enclosed within angle braces `<Tag Name>`. Except few tags, most of the tags have their corresponding closing tags. For example, `<html>` has its closing tag `</html>` and `<body>` tag has its closing tag `</body>` tag etc.

Above example of HTML document uses the following tags −

| Sr.No | Tag & Description |
| :--- | :--- |
| 1 | `<!DOCTYPE...>` This tag defines the document type and HTML version. |
| 2 | `<html>` This tag encloses the complete HTML document and mainly comprises of document header which is represented by `<head>...</head>` and document body which is represented by `<body>...</body>` tags. |
| 3 | `<head>` This tag represents the document's header which can keep other HTML tags like `<title>`, `<link>` etc. |
| 4 | `<title>` The `<title>` tag is used inside the `<head>` tag to mention the document title. |
| 5 | `<body>` This tag represents the document's body which keeps other HTML tags like `<h1>`, `<div>`, `<p>` etc. |
| 6 | `<h1>` This tag represents the heading. |
| 7 | `<p>` This tag represents a paragraph. |

To learn HTML, you will need to study various tags and understand how they behave, while formatting a textual document. Learning HTML is simple as users have to learn the usage of different tags in order to format the text or images to make a beautiful webpage.

World Wide Web Consortium (W3C) recommends to use lowercase tags starting from HTML 4.

## HTML - Elements

### HTML Document Structure

A typical HTML document will have the following structure −

```
<html>
   <head>
      Document header related tags
   </head>
   <body>
      Document body related tags
   </body>
</html>
```

We will study all the header and body tags in subsequent chapters, but for now let's see what is document declaration tag.

### The `<!DOCTYPE>` Declaration

The `<!DOCTYPE>` declaration tag is used by the web browser to understand the version of the HTML used in the document. Current version of HTML is 5 and it makes use of the following declaration −

```
<!DOCTYPE html>
```

There are many other declaration types which can be used in HTML document depending on what version of HTML is being used. We will see more details on this while discussing `<!DOCTYPE...>` tag along with other HTML tags.

## HTML - Attributes

## HTML - Formatting

### Heading Tags

Any document starts with a heading. You can use different sizes for your headings. HTML also has six levels of headings, which use the elements `<h1>`, `<h2>`, `<h3>`, `<h4>`, `<h5>`, and `<h6>`. While displaying any heading, browser adds one line before and one line after that heading.

#### Example

[Live Demo](http://tpcg.io/Oevfe8)
```
<!DOCTYPE html>
<html>
   <head>
      <title>Heading Example</title>
   </head>
   <body>
      <h1>This is heading 1</h1>
      <h2>This is heading 2</h2>
      <h3>This is heading 3</h3>
      <h4>This is heading 4</h4>
      <h5>This is heading 5</h5>
      <h6>This is heading 6</h6>
   </body>
</html>
```
This will produce the following result −
[/html/src/heading_tag.htm](/html/src/heading_tag.htm)

### Paragraph Tag

The `<p>` tag offers a way to structure your text into different paragraphs. Each paragraph of text should go in between an opening `<p>` and a closing `</p>` tag as shown below in the example −

#### Example

[Live Demo](http://tpcg.io/Uo5jZe)
```
<!DOCTYPE html>
<html>
   <head>
      <title>Paragraph Example</title>
   </head>
   <body>
      <p>Here is a first paragraph of text.</p>
      <p>Here is a second paragraph of text.</p>
      <p>Here is a third paragraph of text.</p>
   </body>
</html>
```
This will produce the following result −
[/html/src/paragraph_tag.htm](/html/src/paragraph_tag.htm)

### Line Break Tag

Whenever you use the `<br />` element, anything following it starts from the next line. This tag is an example of an **empty** element, where you do not need opening and closing tags, as there is nothing to go in between them.

The `<br />` tag has a space between the characters `br` and the forward slash. If you omit this space, older browsers will have trouble rendering the line break, while if you miss the forward slash character and just use `<br>` it is not valid in XHTML.

#### Example

[Live Demo](http://tpcg.io/aWg5PG)
```
<!DOCTYPE html>
<html>
   <head>
      <title>Line Break  Example</title>
   </head>
   <body>
      <p>Hello<br />
         You delivered your assignment ontime.<br />
         Thanks<br />
         Mahnaz</p>
   </body>
</html>
```
This will produce the following result −
[/html/src/line_break_tag.htm](/html/src/line_break_tag.htm)

### Centering Content

You can use `<center>` tag to put any content in the center of the page or any table cell.

#### Example

[Live Demo](http://tpcg.io/mVrRPS)
```
<!DOCTYPE html>
<html>
   <head>
      <title>Centring Content Example</title>
   </head>
   <body>
      <p>This text is not in the center.</p>
      <center>
         <p>This text is in the center.</p>
      </center>
   </body>
</html>
```
This will produce following result −
[/html/src/centering_content.htm](/html/src/centering_content.htm)

### Horizontal Lines

Horizontal lines are used to visually break-up sections of a document. The `<hr>` tag creates a line from the current position in the document to the right margin and breaks the line accordingly.

For example, you may want to give a line between two paragraphs as in the given example below −

#### Example

[Live Demo](http://tpcg.io/4iAnXc)
```
<!DOCTYPE html>
<html>
   <head>
      <title>Horizontal Line Example</title>
   </head>
   <body>
      <p>This is paragraph one and should be on top</p>
      <hr />
      <p>This is paragraph two and should be at bottom</p>
   </body>
</html>
```
This will produce the following result −
[/html/src/horizontal_lines.htm](/html/src/horizontal_lines.htm)

Again `<hr />` tag is an example of the **empty** element, where you do not need opening and closing tags, as there is nothing to go in between them.

The `<hr />` element has a space between the characters `hr` and the forward slash. If you omit this space, older browsers will have trouble rendering the horizontal line, while if you miss the forward slash character and just use `<hr>` it is not valid in XHTML.

## HTML - Phrase Tags

## HTML - Meta Tags

## HTML - Comments

## Preserve Formatting

Sometimes, you want your text to follow the exact format of how it is written in the HTML document. In these cases, you can use the preformatted tag `<pre>`.

Any text between the opening `<pre>` tag and the closing `</pre>` tag will preserve the formatting of the source document.

### Example

[Live Demo](http://tpcg.io/e3k3sG)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Preserve Formatting Example</title>
   </head>

   <body>
      <pre>
         function testFunction( strText ){
            alert (strText)
         }
      </pre>
   </body>

</html>
```

This will produce the following result −

[/html/src/preserve_formatting.htm](/html/src/preserve_formatting.htm)

Try using the same code without keeping it inside `<pre>...</pre>` tags.

## Nonbreaking Spaces

Suppose you want to use the phrase "12 Angry Men." Here, you would not want a browser to split the "12, Angry" and "Men" across two lines −

```
An example of this technique appears in the movie "12 Angry Men."
```

In cases, where you do not want the client browser to break text, you should use a nonbreaking space entity `&nbsp;` instead of a normal space. For example, when coding the "12 Angry Men" in a paragraph, you should use something similar to the following code −

### Example

[Live Demo](http://tpcg.io/OhhfWR)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Nonbreaking Spaces Example</title>
   </head>

   <body>
      <p>An example of this technique appears in the movie "12&nbsp;Angry&nbsp;Men."</p>
   </body>

</html>
```

This will produce the following result −

[/html/src/nonbreaking_spaces.htm](/html/src/nonbreaking_spaces.htm)

An `HTML element` is defined by a starting tag. If the element contains other content, it ends with a closing tag, where the element name is preceded by a forward slash as shown below with few tags −

| Start Tag | Content | End Tag |
| --- | --- | --- |
| `<p>` | This is paragraph content. | `</p>` |
| `<h1>` | This is heading content. | `</h1>` |
| `<div>` | This is division content. | `</div>` |
| `<br />` |  |  |

So here `<p>....</p>` is an HTML element, `<h1>...</h1>` is another HTML element. There are some HTML elements which don't need to be closed, such as `<img.../>`, `<hr />` and `<br />` elements. These are known as `void elements`.

HTML documents consists of a tree of these elements and they specify how HTML documents should be built, and what kind of content should be placed in what part of an HTML document.

## HTML Tag vs. Element

An HTML element is defined by a *starting tag*. If the element contains other content, it ends with a *closing tag*.

For example, `<p>` is starting tag of a paragraph and `</p>` is closing tag of the same paragraph but `<p>This is paragraph</p>` is a paragraph element.

## Nested HTML Elements

It is very much allowed to keep one HTML element inside another HTML element −

### Example

[Live Demo](http://tpcg.io/RWo6kx)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Nested Elements Example</title>
   </head>

   <body>
      <h1>This is <i>italic</i> heading</h1>
      <p>This is <u>underlined</u> paragraph</p>
   </body>

</html>
```

This will display the following result −

[/html/src/nested_html_elements.htm](/html/src/nested_html_elements.htm)

We have seen few HTML tags and their usage like heading tags `<h1>, <h2>,` paragraph tag `<p>` and other tags. We used them so far in their simplest form, but most of the HTML tags can also have attributes, which are extra bits of information.

An attribute is used to define the characteristics of an HTML element and is placed inside the element's opening tag. All attributes are made up of two parts − a `name` and a `value`.

*   The `name` is the property you want to set. For example, the paragraph `<p>` element in the example carries an attribute whose name is `align`, which you can use to indicate the alignment of paragraph on the page.
*   The `value` is what you want the value of the property to be set and always put within quotations. The below example shows three possible values of `align` attribute: `left, center` and `right`.

Attribute names and attribute values are case-insensitive. However, the World Wide Web Consortium (W3C) recommends lowercase attributes/attribute values in their HTML 4 recommendation.

### Example

[Live Demo](http://tpcg.io/rJQ2Po)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Align Attribute  Example</title>
   </head>

   <body>
      <p align = "left">This is left aligned</p>
      <p align = "center">This is center aligned</p>
      <p align = "right">This is right aligned</p>
   </body>

</html>
```

This will display the following result −

[/html/src/attributes.htm](/html/src/attributes.htm)

## Core Attributes

The four core attributes that can be used on the majority of HTML elements (although not all) are −

*   `Id`
*   `Title`
*   `Class`
*   `Style`

### The Id Attribute

The `id` attribute of an HTML tag can be used to uniquely identify any element within an HTML page. There are two primary reasons that you might want to use an `id` attribute on an element −

*   If an element carries an `id` attribute as a unique identifier, it is possible to identify just that element and its content.
*   If you have two elements of the same name within a Web page (or style sheet), you can use the `id` attribute to distinguish between elements that have the same name.

We will discuss style sheet in separate tutorial. For now, let's use the `id` attribute to distinguish between two paragraph elements as shown below.

**Example**
```
<p id = "html">This para explains what is HTML</p>
<p id = "css">This para explains what is Cascading Style Sheet</p>
```

### The title Attribute

The `title` attribute gives a suggested title for the element. They syntax for the `title` attribute is similar as explained for `id` attribute −

The behavior of this attribute will depend upon the element that carries it, although it is often displayed as a tooltip when cursor comes over the element or while the element is loading.

**Example**

[Live Demo](http://tpcg.io/Xq2ok1)
```
<!DOCTYPE html>
<html>

   <head>
      <title>The title Attribute Example</title>
   </head>

   <body>
      <h3 title = "Hello HTML!">Titled Heading Tag Example</h3>
   </body>

</html>
```

This will produce the following result −

[/html/src/title_attribute.htm](/html/src/title_attribute.htm)

Now try to bring your cursor over "Titled Heading Tag Example" and you will see that whatever title you used in your code is coming out as a tooltip of the cursor.

### The class Attribute

The `class` attribute is used to associate an element with a style sheet, and specifies the class of element. You will learn more about the use of the `class` attribute when you will learn Cascading Style Sheet (CSS). So for now you can avoid it.

The value of the attribute may also be a space-separated list of class names. For example −
```
class = "className1 className2 className3"
```

### The style Attribute

The `style` attribute allows you to specify Cascading Style Sheet (CSS) rules within the element.

[Live Demo](http://tpcg.io/FreFRI)
```
<!DOCTYPE html>
<html>

   <head>
      <title>The style Attribute</title>
   </head>

   <body>
      <p style = "font-family:arial; color:#FF0000;">Some text...</p>
   </body>

</html>
```

This will produce the following result −

[/html/src/style_attribute.htm](/html/src/style_attribute.htm)

At this point of time, we are not learning CSS, so just let's proceed without bothering much about CSS. Here, you need to understand what are HTML attributes and how they can be used while formatting content.

## Internationalization Attributes

There are three internationalization attributes, which are available for most (although not all) XHTML elements.

*   `dir`
*   `lang`
*   `xml:lang`

### The `dir` Attribute

The `dir` attribute allows you to indicate to the browser about the direction in which the text should flow. The `dir` attribute can take one of two values, as you can see in the table that follows −

| Value | Meaning |
| :--- | :--- |
| `ltr` | Left to right (the default value) |
| `rtl` | Right to left (for languages such as Hebrew or Arabic that are read right to left) |

**Example**

[**Live Demo**](http://tpcg.io/a9JBAz)

```
<!DOCTYPE html>
<html dir = "rtl">

   <head>
      <title>Display Directions</title>
   </head>

   <body>
      This is how IE 5 renders right-to-left directed text.
   </body>

</html>
```

This will produce the following result −

`[/html/src/dir_attribute.htm](/html/src/dir_attribute.htm)`

When `dir` attribute is used within the `<html>` tag, it determines how text will be presented within the entire document. When used within another tag, it controls the text's direction for just the content of that tag.

### The `lang` Attribute

The `lang` attribute allows you to indicate the main language used in a document, but this attribute was kept in HTML only for backwards compatibility with earlier versions of HTML. This attribute has been replaced by the `xml:lang` attribute in new XHTML documents.

The values of the `lang` attribute are ISO-639 standard two-character language codes. Check [**HTML Language Codes: ISO 639**](/html/language_iso_codes.htm) for a complete list of language codes.

**Example**

[**Live Demo**](http://tpcg.io/Hf0XPh)

```
<!DOCTYPE html>
<html lang = "en">

   <head>
      <title>English Language Page</title>
   </head>

   <body>
      This page is using English Language
   </body>

</html>
```

This will produce the following result −

`[/html/src/lang_attribute.htm](/html/src/lang_attribute.htm)`

## The `xml:lang` Attribute

The `xml:lang` attribute is the XHTML replacement for the `lang` attribute. The value of the `xml:lang` attribute should be an ISO-639 country code as mentioned in previous section.

### Generic Attributes

Here's a table of some other attributes that are readily usable with many of the HTML tags.

| Attribute | Options | Function |
| :--- | :--- | :--- |
| `align` | `right`, `left`, `center` | Horizontally aligns tags |
| `valign` | `top`, `middle`, `bottom` | Vertically aligns tags within an HTML element. |
| `bgcolor` | numeric, hexidecimal, RGB values | Places a background color behind an element |
| `background` | URL | Places a background image behind an element. |
| `id` | User Defined | Names an element for use with Cascading Style Sheets. |
| `class` | User Defined | Classifies an element for use with Cascading Style Sheets. |
| `width` | Numeric Value | Specifies the width of tables, images, or table cells. |
| `height` | Numeric Value | Specifies the height of tables, images, or table cells. |
| `title` | User Defined | "Pop-up" title of the elements. |

We will see related examples as we will proceed to study other HTML tags. For a complete list of HTML Tags and related attributes please check reference to [HTML Tags List](/html/html_tags_reference.htm).

If you use a word processor, you must be familiar with the ability to make text bold, italicized, or underlined; these are just three of the ten options available to indicate how text can appear in HTML and XHTML.

## Bold Text

Anything that appears within `<b>...</b>` element, is displayed in bold as shown below −

### Example

[**Live Demo**](http://tpcg.io/5KMKkW)

```
<!DOCTYPE html>
<html>

   <head>
      <title>Bold Text Example</title>
   </head>

   <body>
      <p>The following word uses a <b>bold</b> typeface.</p>
   </body>

</html>
```

This will produce the following result −

`[/html/src/bold_text.htm](/html/src/bold_text.htm)`

## Italic Text

Anything that appears within `<i>...</i>` element is displayed in italicized as shown below −

### Example

[**Live Demo**](http://tpcg.io/OJgqcS)

```
<!DOCTYPE html>
<html>

   <head>
      <title>Italic Text Example</title>
   </head>

   <body>
      <p>The following word uses an <i>italicized</i> typeface.</p>
   </body>

</html>
```

This will produce the following result −

`[/html/src/italic_text.htm](/html/src/italic_text.htm)`

## Underlined Text

Anything that appears within `<u>...</u>` element, is displayed with underline as shown below −

### Example

[**Live Demo**](http://tpcg.io/5Y75MX)

```
<!DOCTYPE html>
<html>

   <head>
      <title>Underlined Text Example</title>
   </head>

   <body>
      <p>The following word uses a <u>underlined</u> typeface.</p>
   </body>

</html>
```

This will produce the following result −

`[/html/src/underlined_text.htm](/html/src/underlined_text.htm)`

## Strike Text

Anything that appears within `<strike>...</strike>` element is displayed with strikethrough, which is a thin line through the text as shown below −

### Example

[**Live Demo**](http://tpcg.io/HIkU7n)

```
<!DOCTYPE html>
<html>

   <head>
      <title>Strike Text Example</title>
   </head>

   <body>
      <p>The following word uses a <strike>strikethrough</strike> typeface.</p>
   </body>

</html>
```

This will produce the following result −

`[/html/src/strike_text.htm](/html/src/strike_text.htm)`

## Monospaced Font

The content of a `<tt>...</tt>` element is written in monospaced font. Most of the fonts are known as variable-width fonts because different letters are of different widths (for example, the letter 'm' is wider than the letter 'i'). In a monospaced font, however, each letter has the same width.

### Example

[**Live Demo**](http://tpcg.io/7XdwHl)

```
<!DOCTYPE html>
<html>

   <head>
      <title>Monospaced Font Example</title>
   </head>

   <body>
      <p>The following word uses a <tt>monospaced</tt> typeface.</p>
   </body>

</html>
```

This will produce the following result −

`[/html/src/monospaced_font.htm](/html/src/monospaced_font.htm)`

## Superscript Text

The content of a `<sup>...</sup>` element is written in superscript; the font size used is the same size as the characters surrounding it but is displayed half a character's height above the other characters.

### Example

[**Live Demo**](http://tpcg.io/ASSDpm)

```
<!DOCTYPE html>
<html>

   <head>
      <title>Superscript Text Example</title>
   </head>

   <body>
      <p>The following word uses a <sup>superscript</sup> typeface.</p>
   </body>

</html>
```

This will produce the following result −

`[/html/src/superscript_text.htm](/html/src/superscript_text.htm)`

## Subscript Text

The content of a `<sub>...</sub>` element is written in subscript; the font size used is the same as the characters surrounding it, but is displayed half a character's height beneath the other characters.

### Example

[**Live Demo**](http://tpcg.io/FS24k4)

```
<!DOCTYPE html>
<html>

   <head>
      <title>Subscript Text Example</title>
   </head>

   <body>
      <p>The following word uses a <sub>subscript</sub> typeface.</p>
   </body>

</html>
```

This will produce the following result −

`[/html/src/subscript_text.htm](/html/src/subscript_text.htm)`

## Inserted Text

Anything that appears within `<ins>...</ins>` element is displayed as inserted text.

### Example

[**Live Demo**](http://tpcg.io/8WK66t)

```
<!DOCTYPE html>
<html>

   <head>
      <title>Inserted Text Example</title>
   </head>

   <body>
      <p>I want to drink <del>cola</del> <ins>wine</ins></p>
   </body>

</html>
```

This will produce the following result −

`[/html/src/inserted_text.htm](/html/src/inserted_text.htm)`

## Deleted Text

任何出现在`<del>...</del>`元素中的内容都会显示为删除文本。

### 示例

[*Live Demo*](http://tpcg.io/HAK4s7)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Deleted Text Example</title>
   </head>

   <body>
      <p>I want to drink <del>cola</del> <ins>wine</ins></p>
   </body>

</html>
```
这将产生以下结果 −
[/html/src/delete_text.htm](/html/src/delete_text.htm)

## Larger Text

`<big>...</big>`元素中的内容会显示为比周围文本大一号的字体，如下所示 −

### 示例

[*Live Demo*](http://tpcg.io/XGxTMW)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Larger Text Example</title>
   </head>

   <body>
      <p>The following word uses a <big>big</big> typeface.</p>
   </body>

</html>
```
这将产生以下结果 −
[/html/src/larger_text.htm](/html/src/larger_text.htm)

## Smaller Text

`<small>...</small>`元素中的内容会显示为比周围文本小一号的字体，如下所示 −

### 示例

[*Live Demo*](http://tpcg.io/BtVDGJ)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Smaller Text Example</title>
   </head>

   <body>
      <p>The following word uses a <small>small</small> typeface.</p>
   </body>

</html>
```
这将产生以下结果 −
[/html/src/smaller_text.htm](/html/src/smaller_text.htm)

## Grouping Content

`<div>`和`<span>`元素允许你将多个元素分组在一起，以创建页面的部分或小节。

例如，你可能希望将页面上的所有脚注放在一个`<div>`元素内，以表明该`<div>`元素内的所有元素都与脚注相关。然后，你可以为这个`<div>`元素附加一个样式，使它们使用一套特殊的样式规则显示。

### 示例

[*Live Demo*](http://tpcg.io/tqWkee)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Div Tag Example</title>
   </head>

   <body>
      <div id = "menu" align = "middle" >
         <a href = "/index.htm">HOME</a> | 
         <a href = "/about/contact_us.htm">CONTACT</a> | 
         <a href = "/about/index.htm">ABOUT</a>
      </div>

      <div id = "content" align = "left" >
         <h5>Content Articles</h5>
         <p>Actual content goes here.....</p>
      </div>
   </body>

</html>
```
这将产生以下结果 −
[/html/src/grouping_content.htm](/html/src/grouping_content.htm)

另一方面，`<span>`元素只能用于对行内元素进行分组。因此，如果你有一部分句子或段落想要分组在一起，你可以使用`<span>`元素，如下所示。

### 示例

[*Live Demo*](http://tpcg.io/R5ONzp)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Span Tag Example</title>
   </head>

   <body>
      <p>This is the example of <span style = "color:green">span tag</span>
         and the <span style = "color:red">div tag</span> alongwith CSS</p>
   </body>

</html>
```
这将产生以下结果 −
[/html/src/span_tag.htm](/html/src/span_tag.htm)

这些标签通常与CSS一起使用，允许你将样式附加到页面的某个部分。

短语标签是为特定目的而设计的，尽管它们的显示方式与你在前一章看到的其他基本标签如`<b>`、`<i>`、`<pre>`和`<tt>`类似。本章将带你了解所有重要的短语标签，让我们开始逐一查看它们。

## Emphasized Text

任何出现在`<em>...</em>`元素中的内容都会显示为强调文本。

### 示例

[*Live Demo*](http://tpcg.io/kT5EwY)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Emphasized Text Example</title>
   </head>

   <body>
      <p>The following word uses an <em>emphasized</em> typeface.</p>
   </body>

</html>
```
这将产生以下结果 −
[/html/src/emphasized_text.htm](/html/src/emphasized_text.htm)

## Marked Text

任何出现在`<mark>...</mark>`元素中的内容都会显示为用黄色墨水标记的效果。

### 示例

[*Live Demo*](http://tpcg.io/nBGxW3)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Marked Text Example</title>
   </head>

   <body>
      <p>The following word has been <mark>marked</mark> with yellow</p>
   </body>

</html>
```
这将产生以下结果 −
[/html/src/marked_text.htm](/html/src/marked_text.htm)

## Strong Text

任何出现在`<strong>...</strong>`元素中的内容都会显示为重要文本。

### 示例

[*Live Demo*](http://tpcg.io/VHJbmy)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Strong Text Example</title>
   </head>

   <body>
      <p>The following word uses a <strong>strong</strong> typeface.</p>
   </body>

</html>
```
这将产生以下结果 −
[/html/src/strong_text.htm](/html/src/strong_text.htm)

## Text Abbreviation

你可以通过将文本放在起始`<abbr>`和结束`</abbr>`标签内来缩写文本。如果存在，`title`属性必须包含完整的描述，不能有其他内容。

### 示例

[*Live Demo*](http://tpcg.io/htjF7E)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Text Abbreviation</title>
   </head>

   <body>
      <p>My best friend's name is  <abbr title = "Abhishek">Abhy</abbr>.</p>
   </body>

</html>
```
这将产生以下结果 −
[/html/src/text_abbreviation.htm](/html/src/text_abbreviation.htm)

## Acronym Element

`<acronym>`元素允许你指明`<acronym>`和`</acronym>`标签之间的文本是一个首字母缩略词。

目前，主流浏览器不会改变`<acronym>`元素内容的显示外观。

### 示例

[*Live Demo*](http://tpcg.io/lN65CX)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Acronym Example</title>
   </head>

   <body>
      <p>This chapter covers marking up text in <acronym>XHTML</acronym>.</p>
   </body>

</html>
```
这将产生以下结果 −
[/html/src/acrony_element.htm](/html/src/acrony_element.htm)

## Text Direction

`<bdo>...</bdo>`元素代表双向文本覆盖，用于覆盖当前的文本方向。

### 示例

[*Live Demo*](http://tpcg.io/kEtHEG)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Text Direction Example</title>
   </head>

   <body>
      <p>This text will go left to right.</p>
      <p><bdo dir = "rtl">This text will go right to left.</bdo></p>
   </body>

</html>
```
这将产生以下结果 −
[/html/src/text_direction.htm](/html/src/text_direction.htm)

## Special Terms

`<dfn>...</dfn>`元素（HTML定义元素）允许你指定你正在引入一个特殊术语。它的用法类似于段落中的斜体单词。

通常，你会在第一次引入关键术语时使用`<dfn>`元素。大多数现代浏览器会以斜体字体渲染`<dfn>`元素的内容。

### 示例

[*Live Demo*](http://tpcg.io/hrkKJl)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Special Terms Example</title>
   </head>

   <body>
      <p>The following word is a <dfn>special</dfn> term.</p>
   </body>

</html>
```
这将产生以下结果 −
[/html/src/special_terms.htm](/html/src/special_terms.htm)

## Quoting Text

When you want to quote a passage from another source, you should put it in between `<blockquote>...</blockquote>` tags.

Text inside a `<blockquote>` element is usually indented from the left and right edges of the surrounding text, and sometimes uses an italicized font.

### Example

[Live Demo](http://tpcg.io/f2dsGJ)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Blockquote Example</title>
   </head>

   <body>
      <p>The following description of XHTML is taken from the W3C Web site:</p>

      <blockquote>XHTML 1.0 is the W3C's first Recommendation for XHTML,following on 
         from earlier work on HTML 4.01, HTML 4.0, HTML 3.2 and HTML 2.0.</blockquote>
   </body>

</html>
```

This will produce the following result −

[/html/src/quoting_text.htm](/html/src/quoting_text.htm)

## Short Quotations

The `<q>...</q>` element is used when you want to add a double quote within a sentence.

### Example

[Live Demo](http://tpcg.io/lOpgn9)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Double Quote Example</title>
   </head>

   <body>
      <p>Amit is in Spain, <q>I think I am wrong</q>.</p>
   </body>

</html>
```

This will produce the following result −

[/html/src/short_quotations.htm](/html/src/short_quotations.htm)

## Text Citations

If you are quoting a text, you can indicate the source placing it between an opening `<cite>` tag and closing `</cite>` tag.

As you would expect in a print publication, the content of the `<cite>` element is rendered in italicized text by default.

### Example

[Live Demo](http://tpcg.io/Efh84I)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Citations Example</title>
   </head>

   <body>
      <p>This HTML tutorial is derived from <cite>W3 Standard for HTML</cite>.</p>
   </body>

</html>
```

This will produce the following result −

[/html/src/text_citations.htm](/html/src/text_citations.htm)

## Computer Code

Any programming code to appear on a Web page should be placed inside `<code>...</code>` tags. Usually the content of the `<code>` element is presented in a monospaced font, just like the code in most programming books.

### Example

[Live Demo](http://tpcg.io/YWhgcJ)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Computer Code Example</title>
   </head>

   <body>
      <p>Regular text. <code>This is code.</code> Regular text.</p>
   </body>

</html>
```

This will produce the following result −

[/html/src/computer_code.htm](/html/src/computer_code.htm)

## Keyboard Text

When you are talking about computers, if you want to tell a reader to enter some text, you can use the `<kbd>...</kbd>` element to indicate what should be typed in, as in this example.

### Example

[Live Demo](http://tpcg.io/PjCgI1)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Keyboard Text Example</title>
   </head>

   <body>
      <p>Regular text. <kbd>This is inside kbd element</kbd> Regular text.</p>
   </body>

</html>
```

This will produce the following result −

[/html/src/keyboard_text.htm](/html/src/keyboard_text.htm)

## Programming Variables

This element is usually used in conjunction with the `<pre>` and `<code>` elements to indicate that the content of that element is a variable.

### Example

[Live Demo](http://tpcg.io/p7iI1K)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Variable Text Example</title>
   </head>

   <body>
      <p><code>document.write("<var>user-name</var>")</code></p>
   </body>

</html>
```

This will produce the following result −

[/html/src/programming_variables.htm](/html/src/programming_variables.htm)

## Program Output

The `<samp>...</samp>` element indicates sample output from a program, and script etc. Again, it is mainly used when documenting programming or coding concepts.

### Example

[Live Demo](http://tpcg.io/2V0rfa)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Program Output Example</title>
   </head>

   <body>
      <p>Result produced by the program is <samp>Hello World!</samp></p>
   </body>

</html>
```

This will produce the following result −

[/html/src/program_output.htm](/html/src/program_output.htm)

## Address Text

The `<address>...</address>` element is used to contain any address.

### Example

[Live Demo](http://tpcg.io/L9qpv5)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Address Example</title>
   </head>

   <body>
      <address>388A, Road No 22, Jubilee Hills -  Hyderabad</address>
   </body>

</html>
```

This will produce the following result −

[/html/src/address_text.htm](/html/src/address_text.htm)

HTML lets you specify metadata - additional important information about a document in a variety of ways. The `<meta>` elements can be used to include name/value pairs describing properties of the HTML document, such as author, expiry date, a list of keywords, document author etc.

The `<meta>` tag is used to provide such additional information. This tag is an empty element and so does not have a closing tag but it carries information within its attributes.

You can include one or more meta tags in your document based on what information you want to keep in your document but in general, meta tags do not impact physical appearance of the document so from appearance point of view, it does not matter if you include them or not.

## Adding Meta Tags to Your Documents

You can add metadata to your web pages by placing `<meta>` tags inside the header of the document which is represented by `<head>` and `</head>` tags. A meta tag can have following attributes in addition to core attributes −

| Sr.No | Attribute & Description |
| --- | --- |
| 1 | **Name** Name for the property. Can be anything. Examples include, keywords, description, author, revised, generator etc. |
| 2 | **content** Specifies the property's value. |
| 3 | **scheme** Specifies a scheme to interpret the property's value (as declared in the content attribute). |
| 4 | **http-equiv** Used for http response message headers. For example, http-equiv can be used to refresh the page or to set a cookie. Values include content-type, expires, refresh and set-cookie. |

## Specifying Keywords

You can use `<meta>` tag to specify important keywords related to the document and later these keywords are used by the search engines while indexing your webpage for searching purpose.

### Example

Following is an example, where we are adding HTML, Meta Tags, Metadata as important keywords about the document.

[Live Demo](http://tpcg.io/Mvd7Nk)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Meta Tags Example</title>
      <meta name = "keywords" content = "HTML, Meta Tags, Metadata" />
   </head>

   <body>
      <p>Hello HTML5!</p>
   </body>

</html>
```

This will produce the following result −

[/html/src/specifying_keywords.htm](/html/src/specifying_keywords.htm)

## Document Description

You can use `<meta>` tag to give a short description about the document. This again can be used by various search engines while indexing your webpage for searching purpose.

### Example

[Live Demo](http://tpcg.io/J78g6J)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Meta Tags Example</title>
      <meta name = "keywords" content = "HTML, Meta Tags, Metadata" />
      <meta name = "description" content = "Learning about Meta Tags." />
   </head>

   <body>
      <p>Hello HTML5!</p>
   </body>

</html>
```

## Document Revision Date

You can use `<meta>` tag to give information about when last time the document was updated. This information can be used by various web browsers while refreshing your webpage.

### Example

[Live Demo](http://tpcg.io/fxucEh)
```
<!DOCTYPE html>
<html>

   <head>
      <title>Meta Tags Example</title>
      <meta name = "keywords" content = "HTML, Meta Tags, Metadata" />
      <meta name = "description" content = "Learning about Meta Tags." />
      <meta name = "revised" content = "Tutorialspoint, 3/7/2014" />
   </head>

   <body>
      <p>Hello HTML5!</p>
   </body>

</html>
```

## Document Refreshing

`<meta>` 标签可用于指定网页自动刷新的间隔时间。

### Example

如果你想让页面每 5 秒刷新一次，请使用以下语法。

[Live Demo](http://tpcg.io/KuBkdG)

```html
<!DOCTYPE html>
<html>
   <head>
      <title>Meta Tags Example</title>
      <meta name = "keywords" content = "HTML, Meta Tags, Metadata" />
      <meta name = "description" content = "Learning about Meta Tags." />
      <meta name = "revised" content = "Tutorialspoint, 3/7/2014" />
      <meta http-equiv = "refresh" content = "5" />
   </head>
   <body>
      <p>Hello HTML5!</p>
   </body>
</html>
```

## Page Redirection

你可以使用 `<meta>` 标签将页面重定向到其他网页。你还可以指定一个时长，以便在若干秒后进行重定向。

### Example

以下是一个在 5 秒后将当前页面重定向到另一个页面的示例。如果你想立即重定向页面，请不要指定 `content` 属性。

[Live Demo](http://tpcg.io/F7fndy)

```html
<!DOCTYPE html>
<html>
   <head>
      <title>Meta Tags Example</title>
      <meta name = "keywords" content = "HTML, Meta Tags, Metadata" />
      <meta name = "description" content = "Learning about Meta Tags." />
      <meta name = "revised" content = "Tutorialspoint, 3/7/2014" />
      <meta http-equiv = "refresh" content = "5; url = https://www.tutorialspoint.com" />
   </head>
   <body>
      <p>Hello HTML5!</p>
   </body>
</html>
```

## Setting Cookies

Cookies 是存储在你计算机上的小型文本文件中的数据，它在 Web 浏览器和 Web 服务器之间交换，以根据你的 Web 应用程序需求跟踪各种信息。

你可以使用 `<meta>` 标签在客户端存储 Cookie，之后 Web 服务器可以利用这些信息来跟踪网站访问者。

### Example

以下是一个在 5 秒后将当前页面重定向到另一个页面的示例。如果你想立即重定向页面，请不要指定 `content` 属性。

[Live Demo](http://tpcg.io/8gIhsi)

```html
<!DOCTYPE html>
<html>
   <head>
      <title>Meta Tags Example</title>
      <meta http-equiv = "cookie" content = "userid = xyz; expires = Wednesday, 08-Aug-15 23:59:59 GMT;" />
   </head>
   <body>
      <p>Hello HTML5!</p>
   </body>
</html>
```

如果你没有包含过期日期和时间，该 Cookie 将被视为会话 Cookie，并在用户退出浏览器时被删除。

**Note** − 你可以查看 [PHP and Cookies](https://www.tutorialspoint.com/php/php_cookies.htm) 教程以获取关于 Cookie 的完整详细信息。

## Setting Author Name

你可以使用 meta 标签在网页中设置作者姓名。参见下面的示例 −

### Example

[Live Demo](http://tpcg.io/W5TIEH)

```html
<!DOCTYPE html>
<html>
   <head>
      <title>Meta Tags Example</title>
      <meta name = "keywords" content = "HTML, Meta Tags, Metadata" />
      <meta name = "description" content = "Learning about Meta Tags." />
      <meta name = "author" content = "Mahnaz Mohtashim" />
   </head>
   <body>
      <p>Hello HTML5!</p>
   </body>
</html>
```

## Specify Character Set

你可以使用 `<meta>` 标签指定网页中使用的字符集。

### Example

默认情况下，Web 服务器和 Web 浏览器使用 ISO-8859-1 (Latin1) 编码来处理网页。以下是一个设置 UTF-8 编码的示例 −

[Live Demo](http://tpcg.io/muVyKF)

```html
<!DOCTYPE html>
<html>
   <head>
      <title>Meta Tags Example</title>
      <meta name = "keywords" content = "HTML, Meta Tags, Metadata" />
      <meta name = "description" content = "Learning about Meta Tags." />
      <meta name = "author" content = "Mahnaz Mohtashim" />
      <meta http-equiv = "Content-Type" content = "text/html; charset = UTF-8" />
   </head>
   <body>
      <p>Hello HTML5!</p>
   </body>
</html>
```

要提供包含传统中文字符的静态页面，网页必须包含一个 `<meta>` 标签来设置 Big5 编码 −

[Live Demo](http://tpcg.io/zHW42k)

```html
<!DOCTYPE html>
<html>
   <head>
      <title>Meta Tags Example</title>
      <meta name = "keywords" content = "HTML, Meta Tags, Metadata" />
      <meta name = "description" content = "Learning about Meta Tags." />
      <meta name = "author" content = "Mahnaz Mohtashim" />
      <meta http-equiv = "Content-Type" content = "text/html; charset = Big5" />
   </head>
   <body>
      <p>Hello HTML5!</p>
   </body>
</html>
```

## Comments

注释是一段会被任何 Web 浏览器忽略的代码。在 HTML 代码中添加注释是一个好习惯，尤其是在复杂的文档中，用于标示文档的各个部分以及为查看代码的任何人提供其他说明。注释有助于你和其他人理解你的代码，并提高代码的可读性。

HTML 注释放置在 `<!-- ... -->` 标签之间。因此，任何放在 `<!-- ... -->` 标签内的内容都将被视为注释，并被浏览器完全忽略。

### Example

[Live Demo](http://tpcg.io/YZPw02)

```html
<!DOCTYPE html>
<html>
   <head>  <!-- Document Header Starts -->
      <title>This is document title</title>
   </head> <!-- Document Header Ends -->
   <body>
      <p>Document content goes here.....</p>
   </body>
</html>
```

这将产生以下结果，而不会显示作为注释部分给出的内容 −

[/html/src/comments.htm](/html/src/comments.htm)

## Valid vs Invalid Comments

注释不能嵌套，这意味着不能在另一个注释内部放置注释。其次，双破折号序列 "--" 不能出现在注释内部，除非它是结束标签 `-->` 的一部分。你还必须确保没有空格在****************************************************