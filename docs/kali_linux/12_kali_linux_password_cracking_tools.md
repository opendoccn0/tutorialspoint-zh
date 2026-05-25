# Kali Linux - 密码破解工具

* * *

在本章中，我们将了解Kali Linux中使用的重要密码破解工具。

## 九头蛇

Hydra是一个登录破解程序，支持多种协议攻击（Cisco AAA、Cisco auth、Cisco enable、CVS、FTP、HTTP(S)-FORM-GET、HTTP(S)-FORM-POST、HTTP(S)-GET、 HTTP(S)-HEAD、HTTP 代理、ICQ、IMAP、IRC、LDAP、MS-SQL、MySQL、NNTP、Oracle Listener、Oracle SID、PC-Anywhere、PC-NFS、POP3、PostgreSQL、RDP、Rexec、Rlogin 、Rsh、SIP、SMB(NT)、SMTP、SMTP 枚举、SNMP v1+v2+v3、SOCKS5、SSH（v1 和 v2）、SSHKEY、Subversion、Teamspeak (TS2)、Telnet、VMware-Auth、VNC 和 XMPP） 。

要打开它，请转到应用程序 → 密码攻击 → 在线攻击 → Hydra。

![九头蛇](img/2b73cdef934435a04066e9c608a343e8.png)

它将打开终端控制台，如下面的屏幕截图所示。

![打开终端](img/3f9b8cb8af94defe1246eb742ce2b3c3.png)

在这种情况下，我们将暴力破解metasploitable机器的FTP服务，其IP为192.168.1.101

![暴力破解](img/009321a05c211738f6ae4960947df27f.png)

我们在 Kali 中创建了一个扩展名为“lst”的单词列表，路径为**usr\share\wordlist\metasploit**。

![分享词汇表](img/ee47a1d01ae421e2ff1c06fc6d1cc067.png)

命令如下 -

```
hydra -l /usr/share/wordlists/metasploit/user -P 
/usr/share/wordlists/metasploit/ passwords ftp://192.168.1.101 –V 

```

其中**–V**是尝试时的用户名和密码

![九头蛇指挥部](img/5dbbcab939d29852418f0869fa89b55d.png)

如下图所示，找到用户名和密码为msfadmin:msfadmin

![管理员密码](img/5b2f47a97859bc86dd80916f715f806c.png)

## 约翰尼

**Johnny**是 John the Ripper 密码破解工具的 GUI。一般用于弱密码。

要打开它，请转到应用程序 → 密码攻击 → johnny。

![约翰尼](img/c5c98b8ea88210ca586ee25fa2d9de6a.png)

在这种情况下，我们将使用以下命令获取 Kali 机器的密码，并在桌面上创建一个文件。

![桌面](img/ab0d36147cbaa11fa4e5228c265be4e1.png)

单击“打开密码文件”→“确定”，所有文件将显示如下图所示。

![打开文件](img/b01d9dde8df94f4ccb089d4cae7c2bf0.png)

单击“开始攻击”。

![开始攻击](img/3870472a3ee8bd6c3a35594b8e8a6ce9.png)

攻击完成后，点击左侧面板中的“密码”，密码将变为无阴影。

![无阴影](img/b0e53739229e7c36f75ac6267fb3afef.png)

## 约翰

**john**是 Johnny GUI 的命令行版本。要启动它，请打开终端并输入**“john”**。

![消除阴影](img/a392881ae809e951552e3a616add4022.png)

如果取消密码隐藏，我们需要编写以下命令 -

```
root@kali:~# unshadow passwd shadow > unshadowed.txt 

```

## 彩虹裂纹

RainbowCrack 软件通过彩虹表查找来破解哈希值。彩虹表是存储在硬盘上的普通文件。一般来说，Rainbow 表可以在网上购买或者可以使用不同的工具进行编译。

要打开它，请转到应用程序→密码攻击→单击“rainbowcrack”。

![彩虹裂纹](img/47a3dbe8b24892df4725ee1d88c29b3c.png)

破解哈希密码的命令是 -

```
rcrack path_to_rainbow_tables -f path_to_password_hash 

```

## SQL字典

它是一个针对SQL Server的字典攻击工具，使用起来非常简单和基础。要打开它，请打开终端并输入**“sqldict”**。它将打开以下视图。

![sql字典](img/ec4f0ceb651ca4ca0aabc833b4938178.png)

在“目标 IP 服务器”下，输入保存 SQL 的服务器的 IP。在“目标帐户”下，输入用户名。然后加载带有密码的文件并单击“开始”直到完成。

## 哈希标识符

它是一种用于识别哈希类型的工具，意味着它们的用途。例如，如果我有一个 HASH，它可以告诉我它是 Linux 还是 Windows HASH。

![哈希标识符](img/d7ee89b4389928f0dcf8eb0c4a539f40.png)

上面的屏幕显示它可以是 MD5 哈希值，并且似乎是域缓存凭据。