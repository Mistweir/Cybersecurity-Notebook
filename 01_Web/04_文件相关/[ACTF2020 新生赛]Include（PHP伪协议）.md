**[ACTF2020 新生赛]Include（PHP伪协议）**



1.根据 URL 栏，可以考虑这是文件包含型漏洞。



2.根据 PHP伪协议 的 php://filter 过滤器，防止文件被过滤，构造：

php://filter/read=convert.base64-encode/resource=flag.php



3.但此时得出来的还是经过 base 编码后的密文，要进行解码。







**附：**

PHP为了方便访问不同类型的资源，设计了一套伪协议封装器，让 include() , file_get_contents() 等标准文件函数能通过 URL 形式操作非文件资源。

（当用户输入被直接拼接到这些函数中，攻击者就能构造伪协议路径，让函数从意外的来源(如 POST 请求体，内联数据，压缩包内部)读取内容，并将数据当作代码或文件来执行）



**主要PHP伪协议类型与利用方式**

1. php://filter：源码泄露与绕过的利器

· 原理：对数据流进行过滤转换，常用于在 include 执行前对文件内容进行编码，从而避免 PHP 代码被解析，直接读出源码。
· 典型Payload：php://filter/read=convert.base64-encode/resource=index.php。服务器会返回 index.php 源码的 Base64 编码。
· 进阶利用：可通过多重过滤器链（如 convert.base64-encode|convert.base64-encode）绕过某些 WAF 的检测；在特定条件下，甚至可利用过滤器链直接实现 RCE。

2. php://input：执行任意 POST 代码

· 原理：一个只读流，用于访问请求的原始 POST 数据。
· 利用条件：在存在文件包含漏洞时，若 allow_url_include=On，攻击者可让 include 指向 php://input，并在 POST Body 中提交 PHP 代码，服务器便会执行该代码。

3. data://：内联数据执行

· 原理：允许将数据直接嵌入 URL 中，类似 Data URI。
· 利用方式：?file=data://text/plain,<?php system('id');?>，可直接执行内联的 PHP 代码，无需依赖文件上传。

4. phar://：触发反序列化的“特洛伊木马”

· 原理：用于访问 PHAR 归档文件内部的内容。
· 核心风险：phar:// 在解析时会自动反序列化其元数据。攻击者可上传一个伪装成图片等合法格式的 PHAR 文件，内含恶意序列化对象，再通过 phar:// 路径触发，利用应用中的 POP 链实现代码执行或文件操作。

5. zip://：访问压缩包内文件

· 原理：直接访问 ZIP 压缩包内的特定文件，无需手动解压。
· 绕过场景：当上传功能仅允许 .zip 格式，但内部可包含 .php 文件时，可通过 zip://路径/压缩包.zip#内部shell.php 的方式包含并执行内部脚本。














