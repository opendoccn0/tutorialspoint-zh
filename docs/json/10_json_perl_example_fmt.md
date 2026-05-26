# JSON 与 Perl

本章介绍如何使用 Perl 编程语言对 JSON 对象进行编码和解码。让我们从准备环境开始使用 Perl for JSON 进行编程。

## 环境

在开始使用 Perl 编码和解码 JSON 之前，您需要安装 `JSON` 模块，该模块可以从 CPAN 获取。下载 `JSON-2.53.tar.gz` 或任何其他最新版本后，请按照以下步骤操作 -

```bash
$tar xvfz JSON-2.53.tar.gz
$cd JSON-2.53
$perl Makefile.PL
$make
$make install
```

## JSON 函数

| 功能 | 图书馆 |
| --- | --- |
| `encode_json` | 将给定的 Perl 数据结构转换为 UTF-8 编码的二进制字符串。 |
| `decode_json` | 解码 JSON 字符串。 |
| `to_json` | 将给定的 Perl 数据结构转换为 json 字符串。 |
| `from_json` | 需要一个 json 字符串并尝试解析它，返回结果引用。 |
| `convert_blessed` | 使用具有 true 值的此函数，以便 Perl 可以在对象的类上使用 `TO_JSON` 方法将对象转换为 JSON。 |

## 在 Perl 中编码 JSON (`encode_json`)

Perl `encode_json()` 函数将给定的 Perl 数据结构转换为 UTF-8 编码的二进制字符串。

### 句法

```perl
$json_text = encode_json ($perl_scalar );
or
$json_text = JSON->new->utf8->encode($perl_scalar);
```

### 例子

以下示例显示了使用 Perl 的 JSON 下的数组 -

```perl
#!/usr/bin/perl
use JSON;

my %rec_hash = ('a' => 1, 'b' => 2, 'c' => 3, 'd' => 4, 'e' => 5);
my $json = encode_json \%rec_hash;
print "$json\n";
```

执行时，这将产生以下结果 -

```json
{"e":5,"c":3,"a":1,"b":2,"d":4}
```

以下示例显示了如何将 Perl 对象转换为 JSON -

```perl
#!/usr/bin/perl

package Emp;
sub new {
   my $class = shift;

   my $self = {
      name => shift,
      hobbies  => shift,
      birthdate  => shift,
   };

   bless $self, $class;
   return $self;
}

sub TO_JSON { return { %{ shift() } }; }

package main;
use JSON;

my $JSON = JSON->new->utf8;
$JSON->convert_blessed(1);

$e = new Emp( "sachin", "sports", "8/5/1974 12:20:03 pm");
$json = $JSON->encode($e);
print "$json\n";
```

执行时，它将产生以下结果 -

```json
{"birthdate":"8/5/1974 12:20:03 pm","name":"sachin","hobbies":"sports"}
```

## 在 Perl 中解码 JSON (`decode_json`)

Perl中的`decode_json()`函数用于在Perl中解码JSON。此函数返回从 json 解码为适当 Perl 类型的值。

### 句法

```perl
$perl_scalar = decode_json $json_text
or
$perl_scalar = JSON->new->utf8->decode($json_text)
```

### 例子

以下示例展示了如何使用 Perl 来解码 JSON 对象。如果您的计算机上尚未安装 `Data::Dumper` 模块，则需要在此处安装它。

```perl
#!/usr/bin/perl
use JSON;
use Data::Dumper;

$json = '{"a":1,"b":2,"c":3,"d":4,"e":5}';

$text = decode_json($json);
print  Dumper($text);
```

执行时，它将产生以下结果 -

```perl
$VAR1 = {
   'e' => 5,
   'c' => 3,
   'a' => 1,
   'b' => 2,
   'd' => 4
};
```