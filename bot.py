# -*- coding: utf-8 -*-
"""
Telegram 机器人 - yoyo原味小屋
功能：欢迎用户，提供菜单、入门、定制选项
"""

import telebot
from telebot import types
import logging

# 配置日志
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# ============ 配置区域 ============
# 在这里替换你的 Telegram Bot Token
TOKEN = '8002512934:AAHF92dy_Up3Hexl_Ggc0vJTrKRo4GyKw2c'

# 欢迎消息
WELCOME_MESSAGE = """💗欢迎来到yoyo原味小屋
💗入🚪｜原味｜定制｜举牌｜"""

# ============ 图片配置 ============
# 菜单图片文件（放在机器人同级目录）
MENU_PHOTOS = [
    'DDD7B7929F7EA08229E56B6587321494.jpg',
    'C0A9B0648CC21E82528DF303F64226D4.jpg', 
    '686908BB7566F3746894596D425F4461.jpg'
]

# ============ 创建机器人实例 ============
bot = telebot.TeleBot(TOKEN)


# ============ 键盘设置 ============
def get_main_keyboard():
    """创建主菜单键盘"""
    markup = types.ReplyKeyboardMarkup(
        resize_keyboard=True,  # 自动调整按钮大小
        one_time_keyboard=False  # 不自动隐藏键盘
    )
    
    # 添加三个主要按钮
    btn_menu = types.KeyboardButton('📋 菜单')
    btn_beginner = types.KeyboardButton('🎓 入门')
    btn_custom = types.KeyboardButton('📢 近期活动')
    
    # 添加按钮到键盘（每行3个）
    markup.add(btn_menu, btn_beginner, btn_custom)
    
    return markup


# ============ 消息处理 ============
@bot.message_handler(commands=['start'])
def send_welcome(message):
    """
    处理 /start 命令
    当用户第一次开始聊天时发送欢迎消息和菜单
    """
    user_first_name = message.from_user.first_name
    logger.info(f"用户 {user_first_name} 开始了对话")
    
    # 发送欢迎消息
    bot.send_message(
        message.chat.id,
        WELCOME_MESSAGE,
        reply_markup=get_main_keyboard()
    )


@bot.message_handler(commands=['help'])
def send_help(message):
    """
    处理 /help 命令
    显示帮助信息
    """
    help_text = """
🤖 机器人使用指南

📌 可用命令：
• /start - 开始使用机器人
• /menu - 查看菜单
• /help - 显示此帮助信息

📋 主要功能：
• 📋 菜单 - 查看商品/服务菜单
• 🎓 入门 - 新手入门指南
• 📢 近期活动 - 查看最新活动

💡 提示：直接点击下方按钮进行操作
"""
    bot.send_message(message.chat.id, help_text)


@bot.message_handler(commands=['menu'])
def show_menu(message):
    """显示菜单和商品图片"""
    chat_id = message.chat.id
    
    # 发送本地商品图片
    import os
    for photo_path in MENU_PHOTOS:
        if os.path.exists(photo_path):
            try:
                with open(photo_path, 'rb') as photo:
                    bot.send_photo(chat_id, photo)
            except Exception as e:
                logger.error(f"发送图片失败 {photo_path}: {e}")
        else:
            logger.warning(f"图片不存在: {photo_path}")
            bot.send_message(chat_id, f"⚠️ 图片未找到: {photo_path}")
    
    # 不再发送菜单文字，只发图片


@bot.message_handler(content_types=['text'])
def handle_all_messages(message):
    """
    处理所有文本消息
    根据按钮文本进行相应回复
    """
    text = message.text.strip()
    chat_id = message.chat.id
    
    logger.info(f"收到消息: {text} from {message.from_user.first_name}")
    
    if text == '📋 菜单':
        show_menu(message)
        
    elif text == '🎓 入门':
        beginner_text = """
🎓 新人入门指南

📖 入门流程：
1️⃣ 选择入门类型
2️⃣ 选择感兴趣的商品/服务
3️⃣ 联系客服确认细节
4️⃣ 支付并等待交付

💡 常见问题：
Q: 两个门有什么区别？
A: qq不支持闲聊，只接受定制，微信可以日常聊天培养感情

Q: 支持哪些支付方式？
A: 先仅支持口令红包，打开支付宝搜索口令红包，带着口令来加qq

Q: 定制需要多长时间？
A: 默认时间为两天，可以加钱增加天数

Q: 入门有什么福利？
A: 不定期有抽奖活动

❓ 更多问题请联系客服
"""
        # 创建内联键盘
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton('💬 QQ入门', callback_data='qq_beginner'))
        markup.add(types.InlineKeyboardButton('📱 微信入门', callback_data='wechat_beginner'))
        bot.send_message(chat_id, beginner_text, reply_markup=markup)
        
    elif text == '📢 近期活动':
        # 发送近期活动图片
        import os
        activity_photo = 'AB4EBEF9C350F1009995657450B9468F.jpg'
        if os.path.exists(activity_photo):
            try:
                with open(activity_photo, 'rb') as photo:
                    bot.send_photo(chat_id, photo)
            except Exception as e:
                logger.error(f"发送图片失败 {activity_photo}: {e}")
                bot.send_message(chat_id, "⚠️ 图片加载失败")
        else:
            logger.warning(f"图片不存在: {activity_photo}")
            bot.send_message(chat_id, f"⚠️ 图片未找到: {activity_photo}")
        bot.send_message(chat_id, custom_text)
        
    elif text in ['/start', '/help', '/menu']:
        # 这些命令已经有专门的处理函数
        pass
        
    else:
        # 未知消息
        unknown_text = """
🤔 未识别的命令

您可以：
• 点击下方按钮选择功能
• 发送 /help 查看帮助
• 发送 /menu 查看菜单

期待为您服务！💗
"""
        bot.send_message(chat_id, unknown_text, reply_markup=get_main_keyboard())


# ============ 错误处理 ============
@bot.message_handler(content_types=['photo'])
def handle_photos(message):
    """处理图片消息 - 帮助获取 file_id"""
    chat_id = message.chat.id
    
    # 获取图片的 file_id（取最大分辨率的那张）
    photo = message.photo[-1]
    file_id = photo.file_id
    
    # 在控制台输出 file_id（方便开发者获取）
    logger.info(f"📸 图片 file_id: {file_id}")
    
    # 告诉用户（开发者模式）
    bot.send_message(
        chat_id, 
        f"✅ 图片已收到！\n\nFile ID:\n`{file_id}`\n\n复制上面的 file_id 到代码中使用。",
        parse_mode='Markdown'
    )

@bot.callback_query_handler(func=lambda call: True)
def handle_callback_query(call):
    """处理内联键盘按钮点击"""
    chat_id = call.message.chat.id
    
    if call.data == 'wechat_beginner':
        wechat_text = """
📱 微信入门指南

1️⃣ qq入门之后
2️⃣ 发送50块口令红包(不抵扣原味)
3️⃣ 发送自己的微信账号
4️⃣ 等待交付

"""
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton('🔙 返回', callback_data='back_beginner'))
        bot.send_message(chat_id, wechat_text, reply_markup=markup)
        
    elif call.data == 'qq_beginner':
        qq_text = """
💬 QQ入门指南

1️⃣ 准备30块口令红包
2️⃣ 带着口令红包添加1378039889
3️⃣ 等待交付
4️⃣ 开始定制原味

"""
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton('🔙 返回', callback_data='back_beginner'))
        bot.send_message(chat_id, qq_text, reply_markup=markup)
        
    elif call.data == 'back_beginner':
        # 返回入门指南
        beginner_text = """
🎓 新人入门指南

📖 入门流程：
1️⃣ 选择入门类型
2️⃣ 选择感兴趣的商品/服务
3️⃣ 联系客服确认细节
4️⃣ 支付并等待交付

💡 常见问题：
Q: 两个门有什么区别？
A: qq不支持闲聊，只接受定制，微信可以日常聊天培养感情

Q: 支持哪些支付方式？
A: 先仅支持口令红包，打开支付宝搜索口令红包，带着口令来加qq

Q: 定制需要多长时间？
A: 默认时间为两天，可以加钱增加天数

Q: 入门有什么福利？
A: 不定期有抽奖活动

❓ 更多问题请联系客服
"""
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton('💬 QQ入门', callback_data='qq_beginner'))
        markup.add(types.InlineKeyboardButton('📱 微信入门', callback_data='wechat_beginner'))
        bot.send_message(chat_id, beginner_text, reply_markup=markup)

@bot.message_handler(content_types=['document', 'audio', 'voice', 'video', 'sticker'])
def handle_other_content(message):
    """处理文档、音频等其他非文本消息"""
    bot.send_message(
        message.chat.id,
        "📎 收到！请直接发送文字消息或点击按钮进行操作~\n如需发送文件，请联系客服"
    )


# ============ 主程序 ============
def main():
    """主函数 - 启动机器人"""
    logger.info("🚀 机器人启动中...")
    logger.info("📱 正在连接 Telegram...")
    
    try:
        # 获取机器人信息
        bot_info = bot.get_me()
        logger.info(f"✅ 机器人已连接：@{bot_info.username}")
        logger.info(f"   机器人名称：{bot_info.first_name}")
    except Exception as e:
        logger.error(f"❌ 连接失败：{e}")
        return
    
    logger.info("💬 开始监听消息...")
    logger.info("按 Ctrl+C 停止机器人")
    
    # 使用 long polling 模式
    # skip_pending=True 跳过历史消息
    # interval=1 设置轮询间隔
    try:
        bot.infinity_polling(
            skip_pending=True,
            interval=1,
            timeout=20
        )
    except KeyboardInterrupt:
        logger.info("\n👋 机器人已停止")
    except Exception as e:
        logger.error(f"❌ 运行错误：{e}")
        main()  # 重新连接


if __name__ == '__main__':
    main()
