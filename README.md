# Text Desensitizer Skill

自动识别并脱敏敏感信息：手机号、身份证号、邮箱、银行卡号、地址。

## 用法

```python
from scripts.desensitizer import Desensitizer
safe = Desensitizer().desensitize("联系人：张三，电话：13800138000")
# → 联系人：张三，电话：138****8000
```

```bash
echo "身份证：110101199001011234" | python scripts/desensitizer.py
```

## 赞助

- 爱发电: https://ifdian.net/a/leisure1994

## License

MIT
