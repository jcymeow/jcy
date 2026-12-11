import json
from tkinter import messagebox
from jcy_view import MagicAffixUnifiedTable
from jcy_constants import *
from jcy_paths import *



class FeatureConfig:
    """
    管理所有功能配置、默认状态以及与功能相关的资源文件路径。
    """
    def __init__(self):
        self.all_features_config = {
            "tabs": [
                {
                    "text": "总体设置",
                    "children":[
                        {
                            "fid": Function.ZHCN.value,
                            "type": RADIO,
                            "text": "网易国服-本地化",
                            "colspan": 100,
                            "params": {
                                Language.ZHCN.value: "国服简中",
                                Language.BNCN.value: "亚服简中",
                                Language.SGCN.value: "松岗简体",
                                Language.ENUS.value: "enUS",
                                Language.ZHTW.value: "繁中翻译",
                                Language.SGTW.value: "松崗繁體",
                            }
                        },
                        {
                            "fid": Function.ZHTW.value,
                            "type": RADIO,
                            "text": "暴雪國際服-本地化",
                            "colspan": 100,
                            "params": {
                                Language.ZHCN.value: "国服简中",
                                Language.BNCN.value: "亚服简中",
                                Language.SGCN.value: "松岗简体",
                                Language.ENUS.value: "enUS",
                                Language.ZHTW.value: "繁中翻译",
                                Language.SGTW.value: "松崗繁體",
                            }
                        },
                        {
                            "fid": Function.SERVER_GAME_VERSION.value,
                            "type": RADIO,
                            "text": "游戏服(数据版本)",
                            "colspan": 50,
                            "params": {
                                "NETEASE": "国服(网易)",
                                "BATTLENET": "国际服(暴雪)",
                            }
                        },
                        {
                            "fid": Function.BACKGROUND_COLOR.value,
                            "type": SPIN,
                            "text": "背景板透明度",
                            "colspan": 50,
                            "params": {
                                "form": 0,
                                "to": 100,
                                "default_value": 75
                            }
                        },
                        {
                            "type": SEPARATOR
                        },
                        {
                            "fid": Function.ARROW_BOLT_TIPS.value,
                            "type": ARRAY,
                            "text": "弓弩弹药量提示",
                            "colspan": 100,
                            "length": 3,
                            "labels": ["白色提示", "黄色提示", "红色提示"],
                            "values": [50, 25, 10],
                            "min": 0,
                            "max": 500,
                        },
                        {
                            "fid": Function.ACT4_WAYPOINT_4.value,
                            "type": SELECT,
                            "text": "Act4小站No.4",
                            "colspan": 33,
                            "params": WAYPOINT_DICT
                        },
                        {
                            "fid": Function.ACT4_WAYPOINT_5.value,
                            "type": SELECT,
                            "text": "Act4小站No.5",
                            "colspan": 33,
                            "params": WAYPOINT_DICT
                        },
                        {
                            "fid": Function.ACT4_WAYPOINT_6.value,
                            "type": SELECT,
                            "text": "Act4小站No.6",
                            "colspan": 33,
                            "params": WAYPOINT_DICT
                        },
                        {
                            "fid": Function.ACT4_WAYPOINT_7.value,
                            "type": SELECT,
                            "text": "Act4小站No.7",
                            "colspan": 33,
                            "params": WAYPOINT_DICT
                        },
                        {
                            "fid": Function.ACT4_WAYPOINT_8.value,
                            "type": SELECT,
                            "text": "Act4小站No.8",
                            "colspan": 33,
                            "params": WAYPOINT_DICT
                        },
                        {
                            "fid": Function.ACT4_WAYPOINT_9.value,
                            "type": SELECT,
                            "text": "Act4小站No.9",
                            "colspan": 33,
                            "params": WAYPOINT_DICT
                        },
                        {
                            "fid": Function.MINI_CUBE.value,
                            "type": RADIO,
                            "text": "迷你盒子位置",
                            "colspan": 100,
                            "params": {
                                "1": "包裹左侧",
                                "5": "包裹中(需要开启:布局.物品栏.扩展)",
                                "2": "包裹右侧",
                                "3": "左下角",
                                "4": "右下角",
                            }
                        },
                        {
                            "fid": Function.MINI_BUTTONS.value,
                            "type": CHECK,
                            "text": "迷你按钮栏",
                            "colspan": 100,
                            "params": {
                                "1": "储物箱",
                                "2": "迷你盒子",
                                "3": "迷你血条",
                                "4": "好友列表",
                                "5": "游戏设置",
                                "6": "知识卷轴",
                                "7": "编年史",
                            }
                        },
                        {
                            "fid": Function.SHOW_ITEMS_SWITCH.value,
                            "type": RADIO,
                            "text": "显示物品开关",
                            "colspan": 30,
                            "params": {
                                "0": "关闭",
                                "1": "开启",
                            }
                        },
                        {
                            "fid": Function.SHOW_ITEMS_SETTING.value,
                            "type": ARRAY,
                            "text": "显示物品设置",
                            "colspan": 70,
                            "length": 5,
                            "labels": ["锚点x", "锚点y", "坐标x", "坐标y", "图片大小"],
                            "values": [1, 1, -40, -40, 1.0],
                            "cols": 5
                        },
                        {
                            "fid": Function.WEAPON_SWAP_SWITCH.value,
                            "type": RADIO,
                            "text": "正副手提示开关",
                            "colspan": 30,
                            "params": {
                                "0": "关闭",
                                "1": "开启",
                            }
                        },
                        {
                            "fid": Function.WEAPON_SWAP_SETTING.value,
                            "type": ARRAY,
                            "text": "正副手提示设置",
                            "colspan": 70,
                            "length": 5,
                            "labels": ["锚点x", "锚点y", "坐标x", "坐标y", "图片大小"],
                            "values": [1, 1, -81, -40, 1.0],
                            "cols": 5
                        },
                    ]
                },
                {
                    "text": "游戏&环境",
                    "children": [
                        {
                            "fid": Function.CONTROLS_SETTING.value,
                            "type": CHECK,
                            "text": "控件设置",
                            "colspan": 100,
                            "params": {
                                "1": "迷你按钮栏",
                                "2": "默开迷你血条",
                                "3": "默开迷你盒子",
                                "5": "储物箱特效"
                            }
                        },
                        {
                            "fid": Function.ESC_SETTING.value,
                            "type": RADIO,
                            "text": "ESC设置",
                            "colspan": 50,
                            "params": {
                                "0": "默认",
                                "1": "单击退出",
                                "2": "双击退出",
                                "3": "双击重开地狱房"
                            }
                        },
                        {
                            "fid": Function.HEALTH_MANA_FORMAT.value,
                            "type": RADIO,
                            "text": "生命法力格式",
                            "colspan": 50,
                            "params": {
                                "0": r"抬头: 分子/分母",
                                "1": r"分子/分母",
                                "2": r"分子",
                            }
                        },
                        {
                            "fid": Function.PORTAL_SKIN.value,
                            "type": RADIO,
                            "text": "传送门皮肤",
                            "colspan": 60,
                            "params": {
                                "0": "默认",
                                "1": "原版红门",
                                "2": "双圈蓝门",
                                "3": "单圈红门",
                                "4": "奖励皮肤",
                            }
                        },
                        {
                            "type": SEPARATOR
                        },
                        {
                            "fid": Function.DISABLE_EFFECTS.value,
                            "type": CHECK,
                            "text": "环境-屏蔽元素",
                            "colspan": 100,
                            "params": {
                                "1": "动画",
                                "2": "崔凡克议会墙壁",
                                "3": "火焰之河岩浆",
                                "7": "混沌界要塞房顶",
                                "4": "混沌避难所大门",
                                "6": "毁灭王座石柱"
                            }
                        },
                        {
                            "fid": Function.ENABLE_POINTER.value,
                            "type": CHECK,
                            "text": "环境-开启指引",
                            "colspan": 100,
                            "params": {
                                "3": "A1兵营",
                                "4": "A2督瑞尔",
                                "8": "A4地狱熔炉",
                                "5": "A4火焰之河",
                                "6": "A5尼拉塞克",
                                "7": "A5世界之石要塞路桥"
                            }
                        },
                        {
                            "fid": Function.WAYPOINT_POINTER.value,
                            "type": RADIO,
                            "text": "环境-小站指引",
                            "colspan": 50,
                            "params": {
                                "0": "默认",
                                "2": "蓝环指引",
                                "3": "长箭头",
                                "4": "双箭头",
                            }
                        },
                        {
                            "fid": Function.MISSION_POINTER.value,
                            "type": RADIO,
                            "text": "环境-任务指引",
                            "colspan": 50,
                            "params": {
                                "0": "默认",
                                "2": "红环指引",
                                "3": "长箭头",
                                "4": "双箭头",
                            }
                        },
                        {
                            "fid": Function.UPSTAIRS_POINTER.value,
                            "type": RADIO,
                            "text": "环境-上口指引",
                            "colspan": 50,
                            "params": {
                                "0": "默认",
                                "2": "黄环指引",
                                "3": "长箭头",
                                "4": "双箭头",
                            }
                        },
                        {
                            "fid": Function.DOWNSTAIRS_POINTER.value,
                            "type": RADIO,
                            "text": "环境-下口指引",
                            "colspan": 50,
                            "params": {
                                "0": "默认",
                                "2": "绿环指引",
                                "3": "长箭头",
                                "4": "双箭头",
                            }
                        },
                        {
                            "fid": Function.NEXTAREA_POINTER.value,
                            "type": RADIO,
                            "text": "环境-邻区指引",
                            "colspan": 50,
                            "params": {
                                "0": "默认",
                                "2": "白环指引"
                            }
                        },
                    ]
                },
                {
                    "text": "角色&技能",
                    "children": [
                        {
                            "fid": Function.COMMON_SETTING.value,
                            "type": CHECK,
                            "text": "通用设置",
                            "colspan": 100,
                            "params": {
                                "1": "屏蔽 地狱火炬/凤凰 火焰风暴特效",
                                "2": "开启 技能图标(需要素材技能LOGO)"
                            }
                        },
                        {
                            "fid": Function.ARROW.value,
                            "type": RADIO,
                            "text": "弓/弩箭特效",
                            "colspan": 50,
                            "params": {
                                "0": "默认",
                                "1": "魔法箭",
                                "2": "冷霜箭",
                                "3": "火焰箭"
                            }
                        },
                        {        
                            "fid": Function.TELEPORT_SKIN.value,
                            "type": RADIO,
                            "text": "传送术皮肤",
                            "colspan": 50,
                            "params": {
                                "0": "默认",
                                "1": "冰霜",
                                "2": "火焰"
                            }
                        },
                        {
                            "fid": Function.SOR_SETTING.value,
                            "type": CHECK,
                            "text": "魔法师",
                            "columns": 4,
                            "colspan": 100,
                            "params": {
                                "1": "取消 雷云风暴吓人特效",
                                "2": "降低 闪电新星亮度",
                                "7": "开启 多头蛇佣兵头像",
                                "5": "开启 灰白色多头蛇",
                                "6": "开启 火弹术->黑色圣光弹",
                            }
                        },
                        {
                            "fid": Function.ASN_SETTING.value,
                            "type": CHECK,
                            "text": "刺客",
                            "colspan": 75,
                            "params": {
                                "1": "马赛克护眼",
                                "2": "取消 影散隐身效果",
                                "3": "开启 陷阱佣兵头像",
                            }
                        },
                        {
                            "fid": Function.DRU_SETTING.value,
                            "type": CHECK,
                            "text": "德鲁伊",
                            "colspan": 25,
                            "params": {
                                "2": "蓝色飓风术"
                            }
                        },
                        {
                            "fid": Function.WAR_SETTING.value,
                            "type": CHECK,
                            "text": "术士",
                            "columns": 4,
                            "colspan": 75,
                            "params": {
                                "1": "紫色 火焰技能",
                                "2": "红色 沸血术",
                                "3": "绿色 咒印:昏沉",
                            }
                        },
                        {
                            "fid": Function.CAIN_SETTING.value,
                            "type": CHECK,
                            "text": "凯恩",
                            "colspan": 25,
                            "params": {
                                "1": "开启 套装光效"
                            }
                        },
                        {
                            "fid": Function.PAL_SETTING.value,
                            "type": CHECK,
                            "text": "圣骑士",
                            "colspan": 50,
                            "params": {
                                "1": "祝锤闪电弹道特效",
                                "2": "蓝色神圣火焰",
                            }
                        },
                        {
                            "fid": Function.RES_PANEL.value,
                            "type": RADIO,
                            "text": "抗性面板",
                            "colspan": 50,
                            "params": {
                                "0": "默认",
                                "1": "右侧",
                                "2": "左下角",
                                "3": "右下角",
                            }
                        },
                        {
                            "fid": Function.SKILL_OFF_SOUNDS.value,
                            "type": CHECK,
                            "text": "技能结束提示音",
                            "colspan": 100,
                            "columns": 5,
                            "flac": True,
                            "params": {
                                "enchant_off": "@skillname52",
                                "frozenarmor_off": "@skillname40",
                                "shiverarmor_off": "@skillname50",
                                "chillingarmor_off": "@skillname60",
                                "energyshield_off": "@skillname58",
                                "shout_off": "@skillname138",
                                "battleorders_off": "@skillname149",
                                "battlecommand_off": "@skillname155",
                                "bonearmor_off": "@skillname68",
                                "venom_off": "@Skillname279",
                                "fade_off": "@Skillname268",
                                "quickness_off": "@Skillname259",
                                "bladeshield_off": "@Skillname278",
                                "holyshield_off": "@skillname117",
                                "cyclonearmor_off": "@Skillname236",
                                "wolf_off": "@Skillname224",
                                "bear_off": "@Skillname229",
                                "markwolf_off": "@SkillnameMetamorphosisWolf",
                                "markbear_off": "@SkillnameMetamorphosisBear",
                                "psychicward_off": "@PsychicWardName",
                                "eldritchblastperiodic_off": "@EldritchBlastName",
                                "hexbane_off": "@BaneHexName",
                                "hexpurge_off": "@PurgeHexName",
                                "hexsiphon_off": "@SiphonHexAN",
                                "consume_off": "@ConsumeName",
                            }
                        },
                    ]
                },
                {
                    "text": "佣兵&怪物",
                    "children": [
                        {
                            "fid": Function.MERCENARY_SETTING.value,
                            "type": ARRAY,
                            "text": "佣兵头像设置",
                            "colspan": 100,
                            "length": 5,
                            "labels": ["坐标X", "坐标Y", "间隔", "透明度", "Tooltip延迟(ms)"],
                            "values": [210, -206, 175, 1.0, 30000],
                            "cols": 5
                        },
                        {
                            "type": "Separator"
                        },
                        {
                            "fid": Function.MONSTER_LIGHT.value,
                            "type": RADIO,
                            "text": "怪物-光源",
                            "colspan": 50,
                            "params": {
                                "0": "默认",
                                "1": "微光",
                                "2": "柔光",
                                "3": "强光",
                            }
                        },
                        {
                            "fid": Function.MONSTER_HEALTH.value,
                            "type": RADIO,
                            "text": "怪物-血条样式",
                            "colspan": 50,
                            "params": {
                                "0": "默认",
                                "1": "加宽加高",
                                "2": "D3风格",
                                "3": "Jerry风格"
                            }
                        },
                        {
                            "fid": Function.MONSTER_COLOR.value,
                            "type": RADIO,
                            "text": "怪物-精英染色",
                            "colspan": 50,
                            "params": {
                                "0": "默认",
                                "1": "随机染色",
                                "2": "白色高亮",
                                "3": "紫色柔和",
                            }
                        },
                        {
                            "fid": Function.MONSTER_MISSILE.value,
                            "type": RADIO,
                            "text": "老鼠刺针/剥皮吹箭样式",
                            "colspan": 50,
                            "params": {
                                "0": "默认",
                                "1": "魔法箭",
                                "2": "冷霜箭",
                                "3": "火焰箭"
                            }
                        },
                        {
                            "fid": Function.MONSTER_AFFIXES.value,
                            "type": RADIO,
                            "text": "怪物-词缀染色",
                            "colspan": 25,
                            "params": {
                                "0": "默认",
                                "1": "开启",
                            }
                        },
                        {
                            "fid": Function.HERALD_SETTING.value,
                            "type": CHECK,
                            "text": "使者指引",
                            "colspan": 75,
                            "params": {
                                "1": "光柱",
                                "2": "巴尔环",
                                "3": "紫色光环",
                                "4": "冰星十字架",
                                "5": "使者Nickname",
                            }
                        },
                    ]
                },
                {
                    "text": "装备&物品",
                    "children": [
                        {
                            "fid": Function.BASE_EFFECTS.value,
                            "type": CHECK,
                            "text": "装备-底材特效",
                            "colspan": 100,
                            "columns": 5,
                            "params": {
                                "5": "底材阶级[¹²³]",
                                "0": "底材阶级[普扩精]",
                                "1": "底材重量",
                                "2": "底材推荐孔数",
                                "3": "防御底材MAX防御",
                                "4": "附带英文",
                                "6": "镶孔高亮",
                            }
                        },
                        {
                            "fid": Function.UNIQUE_EFFECTS.value,
                            "type": CHECK,
                            "text": "装备-独特/暗金装特效",
                            "colspan": 50,
                            "params": {
                                "4": "附带英文",
                                "5": "MAX变量",
                                "6": "吐槽信息",
                            }
                        },
                        {
                            "fid": Function.AFFIX_EFFECTS.value,
                            "type": CHECK,
                            "text": "装备-词缀特效",
                            "colspan": 50,
                            "params": {
                                "1": "英文缩写",
                                "2": "词缀着色"
                            }
                        },
                        {
                            "fid": Function.ITEM_RUNE_SETTING2.value,
                            "type": CHECK,
                            "text": "装备-符文之语特效",
                            "colspan": 50,
                            "params": {
                                "7": "附带英文",
                                "8": "MAX变量",
                                "9": "吐槽信息",
                            }
                        },
                        {
                            "fid": Function.EQIUPMENT_SETTING.value,
                            "type": CHECK,
                            "text": "装备-魔法/蓝装",
                            "colspan": 25,
                            "params": {
                                "2": "开启 自定染色"
                            }
                        },
                        {
                            "fid": Function.MAGIC_ITEM.value,
                            "type": WINDOWS,
                            "text": "装备-魔法/蓝装",
                            "colspan": 25,
                            "params": {
                                "name": "配置染色",
                                "view": MagicAffixUnifiedTable
                            }
                        },
                        {
                            "fid": Function.SETS_EFFECTS.value,
                            "type": CHECK,
                            "text": "装备-套装/绿装特效",
                            "colspan": 50,
                            "params": {
                                "4": "附带英文",
                                "5": "MAX变量",
                                "6": "吐槽信息",
                            }
                        },
                        {
                            "fid": Function.MODEL_EFFECTS.value,
                            "type": CHECK,
                            "text": "装备-开启投掷特效",
                            "colspan": 50,
                            "params": {
                                "2": "标枪类-闪电枪",
                                "3": "飞斧类-闪电拖尾"
                            }
                        },
                        {
                            "fid": Function.UNIQUE_COLOR.value,
                            "type": CHECK,
                            "text": "暗金/独特装备-染紫",
                            "colspan": 100,
                            "params": {
                                "1": "諧角之冠",
                                "2": "奧瑪斯之袍",
                                "3": "蜘蛛之網",
                                "4": "基德的財運"
                            }
                        },
                        {
                            "type": "Separator"
                        },
                        {
                            "fid": Function.ITEM_RUNE_SETTING1.value,
                            "type": CHECK,
                            "text": "符文-设置",
                            "colspan": 70,
                            "params": {
                                "3": "编号",
                                "4": "附带英文",
                                "5": "Logo",
                                "6": "升级公式",
                                "7": "大号加高",
                            }
                        },
                        {
                            "fid": Function.RUNE_COLOR.value,
                            "type": SELECT,
                            "text": "符文-颜色",
                            "colspan": 30,
                            "params": WORD_COLOR
                        },
                        {
                            "fid": Function.ITEM_NAME_STAR.value,
                            "type": CHECK,
                            "text": "★物品名称★",
                            "colspan": 100,
                            "columns": 8,
                            "params": {
                                "wa1": "@wa1",
                                "wa6": "@wa6",
                                "wab": "@wab",
                                "ci0": "@ci0",
                                "ci1": "@ci1",
                                "dgr": "@dgr",
                                "9dg": "@9dg",
                                "7dg": "@7dg",
                                "wa2": "@wa2",
                                "wa7": "@wa7",
                                "wac": "@wac",
                                "ci2": "@ci2",
                                "ci3": "@ci3",
                                "dir": "@dir",
                                "9di": "@9di",
                                "7di": "@7di",
                                "wa3": "@wa3",
                                "wa8": "@wa8",
                                "wad": "@wad",
                                "rin": "@rin",
                                "amu": "@amu",
                                "kri": "@kri",
                                "9kr": "@9kr",
                                "7kr": "@7kr",
                                "wa4": "@wa4",
                                "wa9": "@wa9",
                                "wae": "@wae",
                                "aqv": "@aqv",
                                "cqv": "@cqv",
                                "bld": "@bld",
                                "9bl": "@9bl",
                                "7bl": "@7bl",
                                "wa5": "@wa5",
                                "waa": "@waa",
                                "waf": "@waf",
                                "jew": "@jew",
                            }
                        },
                    ]
                },
                {
                    "text": "开关设置",
                    "children": [
                        {
                            "fid": Function.ENV_ANIMATION_BLOCK.value,
                            "type": SWITCH,
                            "category": "环境",
                            "target": "动画",
                            "event": "屏蔽(启动/开场/过场/结尾动画)"
                        },                       
                        {
                            "fid": Function.ENV_ELEMENT_HIDE.value,
                            "type": SWITCH,
                            "category": "环境",
                            "target": "元素",
                            "event": "隐藏(提升加载速度, 碰撞体积仍然存在)"
                        },
                        {
                            "fid": Function.ENV_TOWER_CELLAR_ADD_POINTER.value,
                            "type": SWITCH,
                            "category": "环境",
                            "target": "A1高塔地牢",
                            "event": "添加方向指引"
                        },
                        {
                            "fid": Function.ENV_TOMB_ADD_POINTER.value,
                            "type": SWITCH,
                            "category": "环境",
                            "target": "A2墓穴",
                            "event": "添加方向指引"
                        },
                        {
                            "fid": Function.ENV_HATE_DURANCE_ADD_POINTER.value,
                            "type": SWITCH,
                            "category": "环境",
                            "target": "A3憎恨囚牢2F小站",
                            "event": "添加方向指引"
                        },
                        {
                            "fid": Function.ENV_WORLD_STONE_ADD_POINTER.value,
                            "type": SWITCH,
                            "category": "环境",
                            "target": "A5世界之石要塞2F小站",
                            "event": "添加方向指引"
                        },
                        {
                            "fid": Function.ENV_WEATHER_EVENT_TERROR_ZONE.value,
                            "type": SWITCH,
                            "category": "环境",
                            "target": "天气事件",
                            "event": "移除恐怖区域切换效果"
                        },
                        {
                            "fid": Function.ENV_VIS_BRIGHTEN.value,
                            "type": SWITCH,
                            "category": "环境",
                            "target": "场景",
                            "event": "提升亮度"
                        },
                        {
                            "fid": Function.EXCEL_LEVELS_MONSTER_DRAW.value,
                            "type": SWITCH,
                            "category": "Excel",
                            "target": "关卡区域",
                            "event": "怪物隔墙可见(不论视野)"
                        },
                        {
                            "fid": Function.EXCEL_MONSTATS_AUTOMAP.value,
                            "type": SWITCH,
                            "category": "Excel",
                            "target": "怪物属性",
                            "event": "Automap动态可见(怪物血条,词缀隐藏)"
                        },
                        {
                            "fid": Function.EXCEL_STATES_REMOVE_BODY.value,
                            "type": SWITCH,
                            "category": "Excel",
                            "target": "状态",
                            "event": "寻找药水/物品后尸体消失"
                        },
                        {
                            "fid": Function.ITEMS_MODEL_HIDE_HELMET.value,
                            "type": SWITCH,
                            "category": "物品",
                            "target": "模型",
                            "event": "隐藏头盔&头环(地面掉落模型也会隐藏, 请注意开启Alt)"
                        },                        
                        {
                            "fid": Function.LAYOUTS_CHARACTER_SELECT_EXTRA.value,
                            "type": SWITCH,
                            "category": "布局",
                            "target": "角色选择",
                            "event": "选择框紧凑化(显示更多角色)"
                        },
                        {
                            "fid": Function.LAYOUTS_CHARACTER_STATS_EXTRA.value,
                            "type": SWITCH,
                            "category": "布局",
                            "target": "角色属性",
                            "event": "扩展(增加各职业施法档位提示)"
                        },
                        {
                            "fid": Function.LAYOUTS_CONTEXTMENU_ZOOMIN.value,
                            "type": SWITCH,
                            "category": "布局",
                            "target": "好友功能菜单",
                            "event": "放大"
                        },
                        {
                            "fid": Function.LAYOUTS_HIRELING_INVENTORY_EXTRA.value,
                            "type": SWITCH,
                            "category": "布局",
                            "target": "佣兵面板",
                            "event": "扩展(增加佣兵信息提示)"
                        },
                        {
                            "fid": Function.LAYOUTS_HOSTILITY_SCALE_UP.value,
                            "type": SWITCH,
                            "category": "布局",
                            "target": "敌意",
                            "event": "强化展示效果"
                        },
                        {
                            "fid": Function.LAYOUTS_INVENTORY_EXTRA.value,
                            "type": SWITCH,
                            "category": "布局",
                            "target": "物品栏",
                            "event": "扩展(收缩装备槽位&添加迷你盒子/公式提示)"
                        },
                        {
                            "fid": Function.LAYOUTS_INVENTORY_ADD_CUBE.value,
                            "type": SWITCH,
                            "category": "布局",
                            "target": "物品栏",
                            "event": "联动迷你盒子"
                        },
                        {
                            "fid": Function.LAYOUTS_MAINMENU_EXTRA.value,
                            "type": SWITCH,
                            "category": "布局",
                            "target": "主页面",
                            "event": "扩展(融合大厅, 移除聊天)"
                        },
                        {
                            "fid": Function.LAYOUTS_MAINMENU_QUICKGAME.value,
                            "type": SWITCH,
                            "category": "布局",
                            "target": "主菜单",
                            "event": "添加快速难度按钮&点击角色创建最高难度游戏"
                        },
                        {
                            "fid": Function.LAYOUTS_PANEL_BORDER_HIDE.value,
                            "type": SWITCH,
                            "category": "布局",
                            "target": "面板",
                            "event": "隐藏边框&铰链"
                        },
                        {
                            "fid": Function.LAYOUTS_PARTY_INFO_EXTRA.value,
                            "type": SWITCH,
                            "category": "布局",
                            "target": "队伍",
                            "event": "展示等级/职业/位置"
                        },
                        {
                            "fid": Function.LAYOUTS_PAUSE_ADD_HELL.value,
                            "type": SWITCH,
                            "category": "布局",
                            "target": "暂停面板",
                            "event": "增加'重开地狱游戏'按钮"
                        },
                        {
                            "fid": Function.LAYOUTS_VENDOR_EXTRA.value,
                            "type": SWITCH,
                            "category": "布局",
                            "target": "商店",
                            "event": "左键单击购买"
                        },
                        {
                            "fid": Function.LOCAL_DATE_FORMAT_TIMESTAMP.value,
                            "type": SWITCH,
                            "category": "本地化",
                            "target": "时间格式",
                            "event": "变为'年-月-日 时:分:秒'"
                        },
                        {
                            "fid": Function.LOCAL_DIABLO_CLONE_ADD_PROGRESS.value,
                            "type": SWITCH,
                            "category": "本地化",
                            "target": "地表暗黑",
                            "event": "增加进度标注"
                        },
                        {
                            "fid": Function.LOCAL_HERALD_ADD_LEVEL.value,
                            "type": SWITCH,
                            "category": "本地化",
                            "target": "使者",
                            "event": "增加等级标注"
                        },
                        {
                            "fid": Function.OBJECTS_CHEST_ADD_FLAME.value,
                            "type": SWITCH,
                            "category": "对象",
                            "target": "箱子",
                            "event": "增加蓝色火苗"
                        },
                        {
                            "fid": Function.OBJECTS_ICE_CAVE_EVIL_URN_ADD_LIGHT.value,
                            "type": SWITCH,
                            "category": "对象",
                            "target": "Act5邪龛",
                            "event": "增加光照效果"
                        },
                        {
                            "fid": Function.SHRINE_EXPERIENCE_EXTRA.value,
                            "type": SWITCH,
                            "category": "祭坛",
                            "target": "经验祭坛",
                            "event": "扩展(增加黑色光圈, 巴尔环)"
                        },
                        {
                            "fid": Function.SHRINE_GEM_EXTRA.value,
                            "type": SWITCH,
                            "category": "祭坛",
                            "target": "宝石祭坛",
                            "event": "扩展(增加黑色光圈, 语音提示, 巴尔环, 宝石标记)"
                        },
                        {
                            "fid": Function.SPRITE_CUBE_TRANSPARENT.value,
                            "type": SWITCH,
                            "category": "精灵图",
                            "target": "迷你盒子",
                            "event": "透明化"
                        },
                        {
                            "fid": Function.TEXTURES_CORNER_SHADOW.value,
                            "type": SWITCH,
                            "category": "纹理",
                            "target": "屏幕四角",
                            "event": "祛除黑雾"
                        },
                        {
                            "fid": Function.VFX_MONSTER_DANGER.value,
                            "type": SWITCH,
                            "category": "特效",
                            "target": "危险怪物",
                            "event": "添加叹号警示(冥河娃娃, 夜神, 电鬼)"
                        },
                    ]
                }
            ],
            "checktable": {
                Function.ITEM_NOTIFICATION.value: "道具提醒",
                Function.MAGIC_ITEM.value: "藍裝染色",
            }

        }

        # ---初始化默认功能状态---
        self.default_feature_states = {
            **{fid: False for fid in self.all_features_config["checktable"]}
        }
        

class FeatureStateManager:
    """
    配置文件操作类
    """
    def __init__(self, config: FeatureConfig):
        self.config = config
        self.loaded_states = {}

    def load_settings(self):
        """
        读取配置文件
        """
        try:
            with open(USER_SETTINGS_PATH, 'r', encoding='utf-8') as f:
                self.loaded_states = json.load(f)

            for fid in self.config.all_features_config["checktable"]:
                if fid not in self.loaded_states:
                    self.loaded_states[fid] = {}

        except json.JSONDecodeError:
            messagebox.showerror("错误", "配置文件损坏，已重置为默认设置。")
            self.loaded_states = self.config.default_feature_states.copy()
        except Exception as e:
            messagebox.showerror("错误", f"读取配置文件失败：{e}\n已重置为默认设置。")
            self.loaded_states = self.config.default_feature_states.copy()


    def save_settings(self, config: dict = None):
        """确保保存完整配置"""
        try:
            with open(USER_SETTINGS_PATH, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)
            print("[保存] 配置写入成功")
        except Exception as e:
            print(f"[错误] 保存失败: {str(e)}")
            raise

