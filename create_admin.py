import os
import sys

# 设置Django环境
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "chatserver.settings")
import django
django.setup()

from django.contrib.auth.models import User

# 创建超级用户
def create_superuser():
    username = 'admin'
    email = 'admin@example.com'
    password = 'admin'
    
    # 检查用户是否已存在
    if User.objects.filter(username=username).exists():
        print(f"用户 '{username}' 已存在")
        user = User.objects.get(username=username)
        # 更新密码
        user.set_password(password)
        user.save()
        print(f"用户 '{username}' 的密码已更新")
    else:
        # 创建新用户
        User.objects.create_superuser(username=username, email=email, password=password)
        print(f"超级用户 '{username}' 创建成功")

if __name__ == '__main__':
    create_superuser()