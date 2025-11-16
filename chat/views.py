from django.shortcuts import redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse, HttpResponseBadRequest
from .models import Room, Message

# API信息视图
def api_info(request):
    """显示API的基本信息和使用说明"""
    api_info = {
        'success': True,
        'message': '聊天服务器API',
        'version': '1.0.0',
        'endpoints': [
            {
                'url': '/api/register/',
                'method': 'POST',
                'description': '用户注册',
                'params': {'username': '用户名', 'password': '密码', 'email': '邮箱（可选）'},
                'requires_auth': False
            },
            {
                'url': '/api/login/',
                'method': 'POST',
                'description': '用户登录',
                'params': {'username': '用户名', 'password': '密码'},
                'requires_auth': False
            },
            {
                'url': '/api/logout/',
                'method': 'POST',
                'description': '用户退出登录',
                'requires_auth': True
            },
            {
                'url': '/api/rooms/',
                'method': 'GET',
                'description': '获取所有聊天房间',
                'requires_auth': True
            },
            {
                'url': '/api/rooms/create/',
                'method': 'POST',
                'description': '创建新的聊天房间',
                'params': {'room_name': '房间名称'},
                'requires_auth': True
            },
            {
                'url': '/api/rooms/<room_name>/',
                'method': 'GET',
                'description': '获取房间信息和消息历史',
                'requires_auth': True
            },
            {
                'url': '/ws/rooms/<room_name>/',
                'method': 'WebSocket',
                'description': 'WebSocket连接，用于实时聊天',
                'requires_auth': False
            }
        ]
    }
    return JsonResponse(api_info)

# 登录API
@csrf_exempt
def login_view(request):
    if request.method == 'POST':
        # 支持表单数据和JSON数据
        if request.content_type == 'application/json':
            import json
            data = json.loads(request.body)
            username = data.get('username')
            password = data.get('password')
        else:
            username = request.POST.get('username')
            password = request.POST.get('password')
        
        if not username or not password:
            return JsonResponse({'success': False, 'error': '用户名和密码不能为空'}, status=400)
            
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return JsonResponse({'success': True, 'message': '登录成功', 'user': user.username})
        else:
            return JsonResponse({'success': False, 'error': '用户名或密码错误'}, status=401)
    else:
        return JsonResponse({'success': False, 'error': '只支持POST请求'}, status=405)

# 用户注册API
@csrf_exempt
def register_view(request):
    if request.method == 'POST':
        # 支持表单数据和JSON数据
        if request.content_type == 'application/json':
            import json
            data = json.loads(request.body)
            username = data.get('username')
            password = data.get('password')
            email = data.get('email', '')
        else:
            username = request.POST.get('username')
            password = request.POST.get('password')
            email = request.POST.get('email', '')
        
        # 验证必要参数
        if not username or not password:
            return JsonResponse({'success': False, 'error': '用户名和密码不能为空'}, status=400)
        
        # 验证用户名长度
        if len(username) < 3:
            return JsonResponse({'success': False, 'error': '用户名至少需要3个字符'}, status=400)
        
        # 验证密码强度
        if len(password) < 6:
            return JsonResponse({'success': False, 'error': '密码至少需要6个字符'}, status=400)
        
        # 检查用户名是否已存在
        from django.contrib.auth.models import User
        if User.objects.filter(username=username).exists():
            return JsonResponse({'success': False, 'error': '用户名已存在'}, status=400)
        
        # 创建新用户
        try:
            user = User.objects.create_user(username=username, password=password, email=email)
            return JsonResponse({'success': True, 'message': '用户注册成功', 'user': user.username})
        except Exception as e:
            return JsonResponse({'success': False, 'error': f'注册失败: {str(e)}'}, status=500)
    else:
        return JsonResponse({'success': False, 'error': '只支持POST请求'}, status=405)

# 退出登录API
@csrf_exempt
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return JsonResponse({'success': True, 'message': '退出登录成功'})
    else:
        return JsonResponse({'success': False, 'error': '只支持POST请求'}, status=405)

# 房间列表API（需要登录）
@login_required
def index(request):
    if request.method == 'GET':
        rooms = Room.objects.all()
        rooms_list = [{'id': room.id, 'name': room.name, 'created_at': room.created_at} for room in rooms]
        return JsonResponse({'success': True, 'rooms': rooms_list})
    else:
        return JsonResponse({'success': False, 'error': '只支持GET请求'}, status=405)

# 创建房间API（需要登录）
@login_required
@csrf_exempt
def create_room_view(request):
    if request.method == 'POST':
        # 支持表单数据和JSON数据
        if request.content_type == 'application/json':
            import json
            data = json.loads(request.body)
            room_name = data.get('room_name')
        else:
            room_name = request.POST.get('room_name')
        
        if not room_name:
            return JsonResponse({'success': False, 'error': '房间名称不能为空'}, status=400)
            
        # 检查房间是否已存在
        room, created = Room.objects.get_or_create(name=room_name)
        if created:
            return JsonResponse({'success': True, 'message': '房间创建成功', 'room': {'id': room.id, 'name': room.name}})
        else:
            return JsonResponse({'success': True, 'message': '房间已存在', 'room': {'id': room.id, 'name': room.name}})
    else:
        return JsonResponse({'success': False, 'error': '只支持POST请求'}, status=405)

# 聊天房间API（需要登录）
@login_required
def room(request, room_name):
    if request.method == 'GET':
        # 确保房间存在
        room, created = Room.objects.get_or_create(name=room_name)
        # 获取房间的消息历史
        messages = Message.objects.filter(room__name=room_name).order_by('created_at')
        messages_list = [
            {'id': msg.id, 'user': msg.user.username, 'content': msg.content, 'created_at': msg.created_at}
            for msg in messages
        ]
        return JsonResponse({
            'success': True,
            'room': {'id': room.id, 'name': room.name},
            'messages': messages_list
        })
    else:
        return JsonResponse({'success': False, 'error': '只支持GET请求'}, status=405)
