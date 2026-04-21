#!/usr/bin/env python3
"""Text Desensitizer - Auto-detect and mask sensitive info."""
import re, sys

class Desensitizer:
    PATTERNS = {
        'phone': (r'1[3-9]\d{9}', lambda m: m[:3] + '****' + m[-4:]),
        'idcard': (r'\d{17}[\dXx]', lambda m: m[:4] + '**********' + m[-4:]),
        'email': (r'[\w.-]+@[\w.-]+\.\w+', lambda m: m.split('@')[0][:2] + '***@' + m.split('@')[1]),
        'bank': (r'\d{16,19}', lambda m: m[:4] + ' **** **** ' + m[-4:]),
        'address': (r'(?:省|市|区|县|镇|乡|村|街|路|号|栋|单元|室)', lambda m: '[地址]'),
    }
    
    def desensitize(self, text, mask='***'):
        result = text
        for name, (pattern, mask_fn) in self.PATTERNS.items():
            for match in re.finditer(pattern, result):
                old = match.group()
                try: new = mask_fn(old)
                except: new = mask
                result = result.replace(old, new, 1)
        return result

def main():
    text = sys.stdin.read() if len(sys.argv) < 2 else sys.argv[1]
    print(Desensitizer().desensitize(text))

if __name__ == '__main__': main()
