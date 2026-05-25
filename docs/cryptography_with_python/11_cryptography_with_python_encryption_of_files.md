# 文件加密

* * *

在Python中，可以在传输到通信通道之前对文件进行加密和解密。为此，您必须使用插件**PyCrypto**。您可以使用下面给出的命令安装此插件。

```
pip install pycrypto

```

![PyCrypto](img/cf39bf822445711a19716f2bd5e39238.png)

## 代码

使用密码保护器加密文件的程序代码如下 -

```
# =================Other Configuration================
# Usages :
usage = "usage: %prog [options] "
# Version
Version="%prog 0.0.1"
# ====================================================
# Import Modules
import optparse, sys,os
from toolkit import processor as ps
def main():
   parser = optparse.OptionParser(usage = usage,version = Version)
   parser.add_option(
      '-i','--input',type = 'string',dest = 'inputfile',
      help = "File Input Path For Encryption", default = None)

   parser.add_option(
      '-o','--output',type = "string",dest = 'outputfile',
      help = "File Output Path For Saving Encrypter Cipher",default = ".")

   parser.add_option(
      '-p','--password',type = "string",dest = 'password',
      help = "Provide Password For Encrypting File",default = None)

   parser.add_option(
      '-p','--password',type = "string",dest = 'password',
      help = "Provide Password For Encrypting File",default = None)

   (options, args)= parser.parse_args()

   # Input Conditions Checkings
   if not options.inputfile or not os.path.isfile(options.inputfile):
      print " [Error] Please Specify Input File Path"
      exit(0)
   if not options.outputfile or not os.path.isdir(options.outputfile):
      print " [Error] Please Specify Output Path"
      exit(0)
   if not options.password:
      print " [Error] No Password Input"
      exit(0)
   inputfile = options.inputfile

   outputfile = os.path.join(
      options.outputfile,os.path.basename(options.inputfile).split('.')[0]+'.ssb')
   password = options.password
   base = os.path.basename(inputfile).split('.')[1]
   work = "E"

   ps.FileCipher(inputfile,outputfile,password,work)
   return

   if __name__ == '__main__':
   main()

```

您可以使用以下命令与密码一起执行加密过程 -

```
python pyfilecipher-encrypt.py -i file_path_for_encryption -o output_path -p password

```

## 输出

执行上面给出的代码时，您可以观察到以下输出 -

![加密过程](img/d01c8466c5cc6ec0943525c802bee86c.png)

### 解释

密码是使用 MD5 哈希算法生成的，值存储在 Windows 系统中简单安全的备份文件中，其中包括如下所示的值 -

![解释](img/4ae7d732844a1bbd0a66c112186be777.png)