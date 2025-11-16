from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Room(models.Model):
    """聊天房间模型"""
    name = models.CharField(max_length=255, unique=True)  # 房间名称
    created_at = models.DateTimeField(auto_now_add=True)  # 创建时间
    updated_at = models.DateTimeField(auto_now=True)  # 更新时间
    
    def __str__(self):
        return self.name

class Message(models.Model):
    """聊天消息模型"""
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='messages')  # 所属房间
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # 发送用户
    content = models.TextField()  # 消息内容
    created_at = models.DateTimeField(auto_now_add=True)  # 发送时间
    
    def __str__(self):
        return f'{self.user.username} in {self.room.name}: {self.content[:50]}...'
