**[极客大挑战 2019]Secret File（文件包含）**

**观察：**

进入靶场后，发现网页上没有明显的可操作空间，于是点击 F12 进入开发者模式，在里面发现了一个文件：`/Archive_room.php`，点击后进入一个新页面，里面出现一个点击按钮，点击之后跳转到一个新页面显示：`没看清么？回去再仔细看看吧`，也就是说中间可能有个过渡页面。

**发现与分析**

1. 既然如此，那么我们使用 bp 抓包，抓到这个中间态，发现有：

   ```html
   <html>
       <title>secret</title>
       <meta charset="UTF-8">
   <?php
       highlight_file(__FILE__);
       error_reporting(0);
       $file=$_GET['file'];
       if(strstr($file,"../")||stristr($file, "tp")||stristr($file,"input")||stristr($file,"data")){
           echo "Oh no!";
           exit();
       }
       include($file); 
   //flag放在了flag.php里
   ?>
   </html>
   ```

2. `include($file)`，是可控输入，是文件包含而不是普通读文件的函数，所以可包含文件。怎样才能“包含一个文件但不让它执行、反而看到原文？”,php 的流封装器就是干这个的。

3. `strstr`和每个后面接上的这是黑名单穷举过滤，**穷举必有漏**。

4. 因此可以构建 payload ：

   ```text
   ?file=php://filter/convert.base64-encode/resource=flag.php
   ```

   ·`php://filter`  告诉 include : 走 filter 封装器，不当普通文件处理

   ·`convert.base64-encode`  读取 flag.php 时把原始字节流做 base64 编码

   ·`resource=flag.php`  被包住的目标文件

在这里，原文变成了 base64 文本， PHP 不会去解析它（输出流里已经没有 <?php 标签了）

附：

1. filter 是什么？

  `php://filter` 是 PHP 的一种元封装器：它本身不指向某个文件，而是套在别的资源上，在读取字节流的过程中做加工/变换。

    语法：
    php://filter/[read=<过滤器1>[/<过滤器2>...]][/resource=<目标文件>]

· convert.base64-encode：一个内置过滤器，把数据转成 base 64 

·resource=... ：真正被打开的文件

·省略 `read=` 时默认就是对读取施加过滤器；等价的完整写法是`php://filter/read=convert.base64-encode/resource=flag.php`

2. 为什么“原文变成了 base64 文本， PHP 不会去解析它（输出流里已经没有 <?php 标签了）”

   因为 PHP 的 include 不区分文件类型，只看内容里有没有 <?php 。也就是把文件内容都进来当 PHP 源码解析。

   所以 <?php 这几个字符在 base64 编码后物理上消失了，编码后的文本不可能再构成 PHP 开始标签， PHP 解析器无从下手，就只能当作普通 HTML 文本吐出来。

   （把“代码”变成了“数据”）
