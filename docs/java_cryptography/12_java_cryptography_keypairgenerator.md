# Java 密码学 - KeyPairGenerator

* * *

Java 提供了**KeyPairGenerator**类。此类用于生成公钥和私钥对。**要使用KeyPairGenerator**类生成密钥，请按照以下步骤操作。

## 第 1 步：创建 KeyPairGenerator 对象

KeyPairGenerator类提供**getInstance()**方法，该方法接受表示所需密钥生成算法的 String 变量，并返回生成密钥的 KeyPairGenerator 对象**。**

 ****使用getInstance()**方法创建**KeyPairGenerator**对象，如下所示。

 **```
//Creating KeyPair generator object
KeyPairGenerator keyPairGen = KeyPairGenerator.getInstance("DSA");

```

## 步骤 2：初始化 KeyPairGenerator 对象

KeyPairGenerator类提供了一个名为**initialize()**的方法，**该**方法用于初始化密钥对生成器。此方法接受表示密钥大小的整数值。

 **使用此方法初始化在上一步中创建的 KeyPairGenerator 对象，如下所示。

```
//Initializing the KeyPairGenerator
keyPairGen.initialize(2048);

```

## 第 3 步：生成 KeyPairGenerator

您可以使用**KeyPairGenerator类的****generateKeyPair()**方法生成**KeyPair**。使用此方法生成密钥对，如下所示。

 ****```
//Generate the pair of keys
KeyPair pair = keyPairGen.generateKeyPair();

```

## 第四步：获取私钥/公钥

**您可以使用getPrivate()**方法从生成的 KeyPair 对象中获取私钥，如下所示。

```
//Getting the private key from the key pair
PrivateKey privKey = pair.getPrivate();

```

**您可以使用getPublic()**方法从生成的 KeyPair 对象中获取公钥，如下所示。

```
//Getting the public key from the key pair
PublicKey publicKey = pair.getPublic();

```

### 例子

**以下示例演示了使用javax.crypto**包的 KeyPairGenerator 类生成密钥的密钥。

[*现场演示*](http://tpcg.io/1PZdgD) *```
import java.security.KeyPair;
import java.security.KeyPairGenerator;
import java.security.PrivateKey;
import java.security.PublicKey;

public class KeyPairGenertor {
   public static void main(String args[]) throws Exception{
      //Creating KeyPair generator object
      KeyPairGenerator keyPairGen = KeyPairGenerator.getInstance("DSA");

      //Initializing the KeyPairGenerator
      keyPairGen.initialize(2048);

      //Generating the pair of keys
      KeyPair pair = keyPairGen.generateKeyPair();

      //Getting the private key from the key pair
      PrivateKey privKey = pair.getPrivate();   

      //Getting the public key from the key pair
      PublicKey publicKey = pair.getPublic(); 
      System.out.println("Keys generated");
   }
}

```

### 输出

上述程序生成以下输出 -

```
Keys generated

```***********