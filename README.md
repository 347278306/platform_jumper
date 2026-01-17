# 平台跳跃游戏 (Platform Jumper)

一款基于Python和pygame开发的3关卡平台跳跃游戏。

## 游戏特性

- **3个关卡**：逐步提升难度的关卡设计
- **游戏元素**：绿色平台、金币收集、紫色敌人移动障碍、终点门
- **音效系统**：包含跳跃、收集、受伤等游戏音效
- **背景音乐**：Patrick de Arteaga提供的免费背景音乐
- **流畅控制**：方向键移动，空格键跳跃

## 游戏操作

| 按键 | 功能 |
|------|------|
| ← → | 左右移动 |
| 空格 | 跳跃 |
| ESC | 返回主菜单 |

## 运行方法

```bash
# 安装依赖
pip install pygame

# 运行游戏
python main.py
```

## 游戏规则

- 收集金币获得分数
- 避开或消灭紫色敌人
- 到达绿色门进入下一关
- 碰到敌人或掉落屏幕失去一条生命
- 3条生命耗尽则游戏结束

## 目录结构

```
platform_jumper/
├── main.py           # 游戏入口
├── game.py           # 主游戏逻辑
├── player.py         # 玩家角色
├── level.py          # 关卡设计
├── platform_block.py # 平台类
├── coin.py           # 金币类
├── enemy.py          # 敌人类
├── gate.py           # 终点门类
├── audio_manager.py  # 音频管理
├── constants.py      # 游戏常量
└── sounds/           # 音效文件
    ├── sfx/          # 音效
    └── music/        # 背景音乐
```

## 音乐来源

背景音乐由 [Patrick de Arteaga](https://patrickdearteaga.com/) 提供
许可证：Creative Commons（免费用于商业用途）

## 开发

使用 ruff 进行代码检查和格式化：
```bash
ruff check --fix .
ruff format .
```
