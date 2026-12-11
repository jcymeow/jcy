from enum import Enum, auto
from jcy_config import *
"""
常量模块
"""

# 互斥体名称
MUTEX_NAME = "Global\\D2R_MOD_JCY_MUTEX"

# 互斥错误 183, 表示互斥体已存在（即已有实例）
ERROR_ALREADY_EXISTS = 183

# 自定义消息ID(通知已有实例, restore窗口)
WM_SHOW_WINDOW = 0x5000

# 控制器名称
APP_NAME = "jcy控制器"

# MOD版本
APP_VERSION = "v1.7.0"

# 发布日期
APP_DATE = "20261211"

# 控制器全称
APP_FULL_NAME = f"{APP_NAME}_{APP_VERSION}"

D2R_DATA_VERSION_URL = (
    "https://gist.githubusercontent.com/jcymeow/"
    "458cf103c56cd62d5b14eb9a65b9e4cd/raw/dataversionbuild.txt"
)

# 控制器窗口默认大小
APP_SIZE = {
    "width": 900,
    "height": 900,
}

# 区服地址
REGION_DOMAIN_MAP = {
    "kr": "kr.actual.battle.net",
    "us": "us.actual.battle.net",
    "eu": "eu.actual.battle.net"
}

# 区服名称
REGION_NAME_MAP = {
    "kr": "亚服",
    "us": "美服",
    "eu": "欧服"
}

# Unicode私有区字符 for 屏蔽道具
UE01A = "" * 41

SWITCH_ON = "1"
SWITCH_OFF = "0"

# 本地化文档
LOCAL_FILES = [
    "bnet.json",
    "commands.json",
    "item-gems.json",
    "item-modifiers.json",
    "item-nameaffixes.json",
    "item-names.json",
    "item-runes.json",
    "keybinds.json",
    "levels.json",
    "mercenaries.json",
    "monsters.json",
    "npcs.json",
    "objects.json",
    "presence-states.json",
    "quests.json",
    "shrines.json",
    "skills.json",
    "ui.json",
    "ui-controller.json",
    "vo.json",
]

# Assets
class Assets(Enum):
    GAME_MODEL = "GameModel"
    RUNE_SKIN = "RuneSkin"
    SKILL_SKIN = "SkillSkin"
    SKILL_LOGO = "SkillLogo"
    FONT_TYPE = "FontType"
    ACT1_HIRE = "Act1Hire"
    ACT2_HIRE = "Act2Hire"
    ACT3_HIRE = "Act3Hire"
    ACT5_HIRE = "Act5Hire"
    HUD_SKIN = "HudSkin"
    MINIHUD_SKIN = "MiniHudSkin"
    OTHERS = "Others"
    TOA = "Token of Absolution"
    MK = "Mephisto Key"
    BANK = "Bank"
    CJW = "CJW"
    AUTOMAP = "Automap"
    SPRITE = "Sprite"
    ARCANE = "Arcane"
    AMA = "Ama"
    SOR = "Sor"
    NEC = "Nec"
    PAL = "Pal"
    BAR = "Bar"
    DRU = "Dru"
    ASN = "Asn"
    WAR = "War"
    MONSTER_HEALTH = "MonsterHealth"

METHOD = "method"
PARAMS = "params"
PREPROCESS_METHOD = "preprocess_method"
APPLY_METHOD = "apply_method"
REMOVE_METHOD = "remove_method"

GAME_MODEL_APPLY = "game_model_apply"
HIRE_SKIN_APPLY = "hire_skin_apply"
HIRE_SKIN_REMOVE = "hire_skin_remove"

ASSET_PATH = "AssetPath"

# <!-- Controller Type
RADIO = "RadioGroup"
CHECK = "CheckGroup"
SWITCH = "SwitchLine"
SPIN = "SpinBox"
TEXT = "Text"
ARRAY = "Array"
SELECT = "Select"
SEPARATOR = "Separator"
LOCATION = "Location"
WINDOWS = "Windows"
# Controller Type -->

# 道具提醒 Keys
ITEM_NOTIFICATIONS = [
    "r01L", "r02L", "r03L", "r04L", "r05L", "r06L", "r07L", "r08L", "r09L", "r10L", "r11L",
    "r12L", "r13L", "r14L", "r15L", "r16L", "r17L", "r18L", "r19L", "r20L", "r21L", "r22L",
    "r23L", "r24L", "r25L", "r26L", "r27L", "r28L", "r29L", "r30L", "r31L", "r32L", "r33L",
    "rin", "amu", "jew", 
    "cm1", "cm2", "cm3", 
    "pk1", "pk2", "pk3",
    "xa1", "xa2", "xa3", "xa4", "xa5",
]

# 小站dict
WAYPOINT_DICT = {
    "": "-",
    "Act 1 - Town": "Act1 俠盜營地",
    "Act 1 - Wilderness 2": "Act1 冰冷之原",
    "Act 1 - Wilderness 3": "Act1 亂石曠野",
    "Act 1 - Wilderness 4": "Act1 黑暗森林",
    "Act 1 - Wilderness 5": "Act1 黑色荒地",
    "Act 1 - Courtyard 1": "Act1 外側迴廊",
    "Act 1 - Jail 1": "Act1 監牢第一層",
    "Act 1 - Courtyard 2": "Act1 內側迴廊",
    "Act 1 - Catacombs 2": "Act1 地下墓穴第二層",
    "Act 2 - Town": "Act2 魯高因",
    "Act 2 - Sewer 1 B": "Act2 下水道第二層",
    "Act 2 - Desert 2": "Act2 乾土高地",
    "Act 2 - Tomb 2 B": "Act2 死亡之殿第二層",
    "Act 2 - Desert 3": "Act2 遙遠的緑洲",
    "Act 2 - Desert 4": "Act2 失落古城",
    "Act 2 - Basement 1": "Act2 皇宮地窖第一層",
    "Act 2 - Arcane": "Act2 秘法聖殿",
    "Act 2 - Valley of the Kings": "Act2 賢者之谷",
    "Act 3 - Town": "Act3 庫拉斯特港口",
    "Act 3 - Jungle 1": "Act3 蜘蛛森林",
    "Act 3 - Jungle 2": "Act3 大沼澤",
    "Act 3 - Jungle 3": "Act3 剝皮叢林",
    "Act 3 - Kurast 1": "Act3 庫拉斯特下層",
    "Act 3 - Kurast 2": "Act3 庫拉斯特市集",
    "Act 3 - Kurast 3": "Act3 庫拉斯特上層",
    "Act 3 - Travincal": "Act3 崔凡克",
    "Act 3 - Mephisto 2": "Act3 憎恨囚牢第二層",
    "Act 4 - Town": "Act4 混沌界要塞",
    "Act 4 - Mesa 3": "Act4 罪罰之城",
    "Act 4 - Lava 1": "Act4 火焰之河",
    "Act 5 - Town": "Act5 哈洛加斯",
    "Act 5 - Barricade 1": "Act5 冰凍高地",
    "Act 5 - Barricade 2": "Act5 亞瑞特高原",
    "Act 5 - Ice Cave 1": "Act5 水晶通道",
    "Act 5 - Ice Cave 2": "Act5 冰河小徑",
    "Act 5 - Temple 2": "Act5 痛苦之廳",
    "Act 5 - Barricade Snow": "Act5 冰凍苔原",
    "Act 5 - Ice Cave 3": "Act5 先祖之路",
    "Act 5 - Baal Temple 2": "Act5 世界之石要塞第二層"
}

WORD_COLOR = {
    "": "默认",
    "ÿc1": "珊瑚红 #FF5151",
    "ÿc6": "暗夜黑 #010101",
    "ÿc;": "电光紫 #B001FF",
    "ÿcM": "迷幻紫 #9F4FFC",
    "ÿcK": "石板灰 #676767",
    "ÿc2": "荧光绿 #01FF01",
    "ÿc7": "暗金色 #D1C480",
    "ÿcA": "深草绿 #018301",
    "ÿcO": "电光青 #08A8DE",
    "ÿcT": "铁锈红 #D14242",
    "ÿc8": "琥珀金 #FFAA01",
    "ÿc<": "翡翠绿 #01CA01",
    "ÿcP": "芭比粉 #FF83FF",
    "ÿcU": "淡冰蓝 #85C7FF",
    "ÿc4": "香槟金 #C9B57A",
    "ÿc9": "柠檬黄 #FFFF68",
    "ÿcC": "电光绿 #01FC01",
    "ÿcQ": "薰衣蓝 #ACACFF",
    "ÿcV": "正红色 #FF0101",
    "ÿc5": "暗铁灰 #6D6D6D",
    "ÿc0": "极光白 #FFFFFF",
    "ÿcE": "亮灰色 #F0F0F0",
    "ÿcS": "月光黄 #FFFF79",
}

# 恐怖区域API
TERROR_ZONE_API = {
    "1" : ["https://asia.d2tz.info/terror_zone?mode=online", "https://api.d2tz.info/terror_zone?mode=online"],
    "2": ["https://api.d2-trade.com.cn/api/query/tz_online/zh-cn"],
}

# 装备底材
ITEM_BASE = [
    "2ax",
    "2hs",
    "6bs",
    "6cb",
    "6cs",
    "6hb",
    "6hx",
    "6l7",
    "6lb",
    "6ls",
    "6lw",
    "6lx",
    "6mx",
    "6rx",
    "6s7",
    "6sb",
    "6ss",
    "6sw",
    "6ws",
    "72a",
    "72h",
    "7ar",
    "7ax",
    "7b7",
    "7b8",
    "7ba",
    "7bk",
    "7bl",
    "7br",
    "7bs",
    "7bt",
    "7bw",
    "7cl",
    "7cm",
    "7cr",
    "7cs",
    "7dg",
    "7di",
    "7fb",
    "7fc",
    "7fl",
    "7ga",
    "7gd",
    "7gi",
    "7gl",
    "7gm",
    "7gs",
    "7gw",
    "7h7",
    "7ha",
    "7ja",
    "7kr",
    "7la",
    "7ls",
    "7lw",
    "7m7",
    "7ma",
    "7mp",
    "7mt",
    "7o7",
    "7p7",
    "7pa",
    "7pi",
    "7qr",
    "7qs",
    "7s7",
    "7s8",
    "7sb",
    "7sc",
    "7sm",
    "7sp",
    "7sr",
    "7ss",
    "7st",
    "7ta",
    "7tk",
    "7tr",
    "7ts",
    "7tw",
    "7vo",
    "7wa",
    "7wb",
    "7wc",
    "7wd",
    "7wh",
    "7wn",
    "7ws",
    "7xf",
    "7yw",
    "8bs",
    "8cb",
    "8cs",
    "8hb",
    "8hx",
    "8l8",
    "8lb",
    "8ls",
    "8lw",
    "8lx",
    "8mx",
    "8rx",
    "8s8",
    "8sb",
    "8ss",
    "8sw",
    "8ws",
    "92a",
    "92h",
    "9ar",
    "9ax",
    "9b7",
    "9b8",
    "9b9",
    "9ba",
    "9bk",
    "9bl",
    "9br",
    "9bs",
    "9bt",
    "9bw",
    "9cl",
    "9cm",
    "9cr",
    "9cs",
    "9dg",
    "9di",
    "9fb",
    "9fc",
    "9fl",
    "9ga",
    "9gd",
    "9gi",
    "9gl",
    "9gm",
    "9gs",
    "9gw",
    "9h9",
    "9ha",
    "9ja",
    "9kr",
    "9la",
    "9ls",
    "9lw",
    "9m9",
    "9ma",
    "9mp",
    "9mt",
    "9p9",
    "9pa",
    "9pi",
    "9qr",
    "9qs",
    "9s8",
    "9s9",
    "9sb",
    "9sc",
    "9sm",
    "9sp",
    "9sr",
    "9ss",
    "9st",
    "9ta",
    "9tk",
    "9tr",
    "9ts",
    "9tw",
    "9vo",
    "9wa",
    "9wb",
    "9wc",
    "9wd",
    "9wh",
    "9wn",
    "9ws",
    "9xf",
    "9yw",
    "aar",
    "am1",
    "am2",
    "am3",
    "am4",
    "am5",
    "am6",
    "am7",
    "am8",
    "am9",
    "ama",
    "amb",
    "amc",
    "amd",
    "ame",
    "amf",
    "axe",
    "axf",
    "ba1",
    "ba2",
    "ba3",
    "ba4",
    "ba5",
    "ba6",
    "ba7",
    "ba8",
    "ba9",
    "baa",
    "bab",
    "bac",
    "bad",
    "bae",
    "baf",
    "bal",
    "bar",
    "bax",
    "bhm",
    "bkf",
    "bld",
    "brn",
    "brs",
    "bsd",
    "bsh",
    "bst",
    "bsw",
    "btl",
    "btx",
    "buc",
    "bwn",
    "cap",
    "cbw",
    "ces",
    "chn",
    "ci0",
    "ci1",
    "ci2",
    "ci3",
    "clb",
    "clm",
    "clw",
    "crn",
    "crs",
    "cst",
    "dgr",
    "dir",
    "dr1",
    "dr2",
    "dr3",
    "dr4",
    "dr5",
    "dr6",
    "dr7",
    "dr8",
    "dr9",
    "dra",
    "drb",
    "drc",
    "drd",
    "dre",
    "drf",
    "fhl",
    "fla",
    "flb",
    "flc",
    "fld",
    "ful",
    "gax",
    "ghm",
    "gis",
    "gix",
    "glv",
    "gma",
    "gsc",
    "gsd",
    "gth",
    "gts",
    "gwn",
    "hal",
    "hax",
    "hbl",
    "hbt",
    "hbw",
    "hgl",
    "hla",
    "hlm",
    "hxb",
    "jav",
    "kit",
    "kri",
    "ktr",
    "lax",
    "lbb",
    "lbl",
    "lbt",
    "lbw",
    "lea",
    "lgl",
    "lrg",
    "lsd",
    "lst",
    "ltp",
    "lwb",
    "lxb",
    "mac",
    "mau",
    "mbl",
    "mbt",
    "mgl",
    "mpi",
    "msk",
    "mst",
    "mxb",
    "ne1",
    "ne2",
    "ne3",
    "ne4",
    "ne5",
    "ne6",
    "ne7",
    "ne8",
    "ne9",
    "nea",
    "neb",
    "ned",
    "nee",
    "nef",
    "neg",
    "ob1",
    "ob2",
    "ob3",
    "ob4",
    "ob5",
    "ob6",
    "ob7",
    "ob8",
    "ob9",
    "oba",
    "obb",
    "obc",
    "obd",
    "obe",
    "obf",
    "pa1",
    "pa2",
    "pa3",
    "pa4",
    "pa5",
    "pa6",
    "pa7",
    "pa8",
    "pa9",
    "paa",
    "pab",
    "pac",
    "pad",
    "pae",
    "paf",
    "pax",
    "pik",
    "pil",
    "plt",
    "qui",
    "rng",
    "rxb",
    "sbb",
    "sbr",
    "sbw",
    "scl",
    "scm",
    "scp",
    "scy",
    "skp",
    "skr",
    "sml",
    "spc",
    "spk",
    "spl",
    "spr",
    "spt",
    "ssd",
    "ssp",
    "sst",
    "stu",
    "swb",
    "tax",
    "tbl",
    "tbt",
    "tgl",
    "tkf",
    "tow",
    "tri",
    "tsp",
    "uap",
    "uar",
    "ucl",
    "uea",
    "uh9",
    "uhb",
    "uhc",
    "uhg",
    "uhl",
    "uhm",
    "uhn",
    "uit",
    "ukp",
    "ula",
    "ulb",
    "ulc",
    "uld",
    "ulg",
    "ulm",
    "ult",
    "umb",
    "umc",
    "umg",
    "uml",
    "ung",
    "uow",
    "upk",
    "upl",
    "urg",
    "urn",
    "urs",
    "ush",
    "usk",
    "utb",
    "utc",
    "utg",
    "uth",
    "utp",
    "uts",
    "utu",
    "uuc",
    "uui",
    "uul",
    "uvb",
    "uvc",
    "uvg",
    "vbl",
    "vbt",
    "vgl",
    "vou",
    "wa1",
    "wa2",
    "wa3",
    "wa4",
    "wa5",
    "wa6",
    "wa7",
    "wa8",
    "wa9",
    "waa",
    "wab",
    "wac",
    "wad",
    "wae",
    "waf",
    "wax",
    "whm",
    "wnd",
    "wrb",
    "wsc",
    "wsd",
    "wsp",
    "wst",
    "xap",
    "xar",
    "xcl",
    "xea",
    "xh9",
    "xhb",
    "xhg",
    "xhl",
    "xhm",
    "xhn",
    "xit",
    "xkp",
    "xla",
    "xlb",
    "xld",
    "xlg",
    "xlm",
    "xlt",
    "xmb",
    "xmg",
    "xml",
    "xng",
    "xow",
    "xpk",
    "xpl",
    "xrg",
    "xrn",
    "xrs",
    "xsh",
    "xsk",
    "xtb",
    "xtg",
    "xth",
    "xtp",
    "xts",
    "xtu",
    "xuc",
    "xui",
    "xul",
    "xvb",
    "xvg",
    "ywn",
    "zhb",
    "zlb",
    "zmb",
    "ztb",
    "zvb",

]

# 道具字典<Key, 模型>
ITEM_MISC = {
    "skc": "data/hd/items/misc/gem/chipped_skull.json",
    "gcy": "data/hd/items/misc/gem/chipped_topaz.json",
    "gcv": "data/hd/items/misc/gem/chipped_amethyst.json",
    "gcb": "data/hd/items/misc/gem/chipped_saphire.json",
    "gcr": "data/hd/items/misc/gem/chipped_ruby.json",
    "gcg": "data/hd/items/misc/gem/chipped_emerald.json",
    "gcw": "data/hd/items/misc/gem/chipped_diamond.json",
    "skf": "data/hd/items/misc/gem/flawed_skull.json",
    "gfy": "data/hd/items/misc/gem/flawed_topaz.json",
    "gfv": "data/hd/items/misc/gem/flawed_amethyst.json",
    "gfb": "data/hd/items/misc/gem/flawed_saphire.json",
    "gfr": "data/hd/items/misc/gem/flawed_ruby.json",
    "gfg": "data/hd/items/misc/gem/flawed_emerald.json",
    "gfw": "data/hd/items/misc/gem/flawed_diamond.json",
    "sku": "data/hd/items/misc/gem/skull.json",
    "gsy": "data/hd/items/misc/gem/topaz.json",
    "gsv": "data/hd/items/misc/gem/amethyst.json",
    "gsb": "data/hd/items/misc/gem/saphire.json",
    "gsr": "data/hd/items/misc/gem/ruby.json",
    "gsg": "data/hd/items/misc/gem/emerald.json",
    "gsw": "data/hd/items/misc/gem/diamond.json",
    "skl": "data/hd/items/misc/gem/flawless_skull.json",
    "gly": "data/hd/items/misc/gem/flawless_topaz.json",
    "gzv": "data/hd/items/misc/gem/flawless_amethyst.json",
    "glb": "data/hd/items/misc/gem/flawless_saphire.json",
    "glr": "data/hd/items/misc/gem/flawless_ruby.json",
    "glg": "data/hd/items/misc/gem/flawless_emerald.json",
    "glw": "data/hd/items/misc/gem/flawless_diamond.json",
    "skz": "data/hd/items/misc/gem/perfect_skull.json",
    "gpy": "data/hd/items/misc/gem/perfect_topaz.json",
    "gpv": "data/hd/items/misc/gem/perfect_amethyst.json",
    "gpb": "data/hd/items/misc/gem/perfect_saphire.json",
    "gpr": "data/hd/items/misc/gem/perfect_ruby.json",
    "gpg": "data/hd/items/misc/gem/perfect_emerald.json",
    "gpw": "data/hd/items/misc/gem/perfect_diamond.json",
    "r01": "data/hd/items/misc/rune/el_rune.json",
    "r02": "data/hd/items/misc/rune/eld_rune.json",
    "r03": "data/hd/items/misc/rune/tir_rune.json",
    "r04": "data/hd/items/misc/rune/nef_rune.json",
    "r05": "data/hd/items/misc/rune/eth_rune.json",
    "r06": "data/hd/items/misc/rune/ith_rune.json",
    "r07": "data/hd/items/misc/rune/tal_rune.json",
    "r08": "data/hd/items/misc/rune/ral_rune.json",
    "r09": "data/hd/items/misc/rune/ort_rune.json",
    "r10": "data/hd/items/misc/rune/thul_rune.json",
    "r11": "data/hd/items/misc/rune/amn_rune.json",
    "r12": "data/hd/items/misc/rune/sol_rune.json",
    "r13": "data/hd/items/misc/rune/shael_rune.json",
    "r14": "data/hd/items/misc/rune/dol_rune.json",
    "r15": "data/hd/items/misc/rune/hel_rune.json",
    "r16": "data/hd/items/misc/rune/io_rune.json",
    "r17": "data/hd/items/misc/rune/lum_rune.json",
    "r18": "data/hd/items/misc/rune/ko_rune.json",
    "r19": "data/hd/items/misc/rune/fal_rune.json",
    "r20": "data/hd/items/misc/rune/lem_rune.json",
    "r21": "data/hd/items/misc/rune/pul_rune.json",
    "r22": "data/hd/items/misc/rune/um_rune.json",
    "r23": "data/hd/items/misc/rune/mal_rune.json",
    "r24": "data/hd/items/misc/rune/ist_rune.json",
    "r25": "data/hd/items/misc/rune/gul_rune.json",
    "r26": "data/hd/items/misc/rune/vex_rune.json",
    "r27": "data/hd/items/misc/rune/ohm_rune.json",
    "r28": "data/hd/items/misc/rune/lo_rune.json",
    "r29": "data/hd/items/misc/rune/sur_rune.json",
    "r30": "data/hd/items/misc/rune/ber_rune.json",
    "r31": "data/hd/items/misc/rune/jah_rune.json",
    "r32": "data/hd/items/misc/rune/cham_rune.json",
    "r33": "data/hd/items/misc/rune/zod_rune.json",
    "hp1": "data/hd/items/misc/potion/lesser_healing_potion.json",
    "hp2": "data/hd/items/misc/potion/light_healing_potion.json",
    "hp3": "data/hd/items/misc/potion/healing_potion2.json",
    "hp4": "data/hd/items/misc/potion/strong_healing_potion.json",
    "hp5": "data/hd/items/misc/potion/greater_healing_potion.json",
    "mp1": "data/hd/items/misc/potion/lesser_mana_potion.json",
    "mp2": "data/hd/items/misc/potion/light_mana_potion.json",
    "mp3": "data/hd/items/misc/potion/mana_potion2.json",
    "mp4": "data/hd/items/misc/potion/strong_mana_potion.json",
    "mp5": "data/hd/items/misc/potion/greater_mana_potion.json",
    "gpl": "data/hd/items/weapon/potion/choking_gas_potion.json",
    "gpm": "data/hd/items/weapon/potion/rancid_gas_potion.json",
    "gps": "data/hd/items/weapon/potion/strangling_gas_potion.json",
    "opl": "data/hd/items/weapon/potion/exploding_potion.json",
    "opm": "data/hd/items/weapon/potion/fulminating_potion.json",
    "ops": "data/hd/items/weapon/potion/oil_potion.json",
    "vps": "data/hd/items/misc/potion/stamina_potion.json",
    "yps": "data/hd/items/misc/potion/antidote_potion.json",
    "wms": "data/hd/items/misc/potion/thawing_potion.json",
    "rvs": "data/hd/items/misc/potion/rejuv_potion.json",
    "rvl": "data/hd/items/misc/potion/full_rejuv_potion.json",
    "aqv": "data/hd/items/misc/quiver/arrows.json",
    "cqv": "data/hd/items/misc/quiver/bolts.json",
    "tsc": "data/hd/items/misc/scroll/town_portal_scroll.json",
    "isc": "data/hd/items/misc/scroll/identify_scroll.json",
    "key": "data/hd/items/misc/key/skeleton_key.json",
    "cm1": "data/hd/items/misc/charm/charm_small.json",
    "cm2": "data/hd/items/misc/charm/charm_medium.json",
    "cm3": "data/hd/items/misc/charm/charm_large.json",
    "jew": "data/hd/items/misc/jewel/jewel.json",
    "gds": "data/hd/items/misc/gold/gold_small.json",
    "gdm": "data/hd/items/misc/gold/gold_medium.json",
    "gdl": "data/hd/items/misc/gold/gold_large.json",
    "gdx": "data/hd/items/misc/gold/gold_xlarge.json",
}

# 自定义声音
CUSTOM_SOUNDS = {
    # Item
    "sc":                 {True: r"item\sc.flac",                  False: r"item\item_charm_hd.flac",   "path": "data/hd/global/sfx/item/sc.flac"},
    "lc":                 {True: r"item\lc.flac",                  False: r"item\item_charm_hd.flac",   "path": "data/hd/global/sfx/item/lc.flac"},  
    "gc":                 {True: r"item\gc.flac",                  False: r"item\item_charm_hd.flac",   "path": "data/hd/global/sfx/item/gc.flac"},
    "r01":                {True: r"item\r01.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r31.flac"},
    "r02":                {True: r"item\r02.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r32.flac"},
    "r03":                {True: r"item\r03.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r33.flac"},
    "r04":                {True: r"item\r04.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r24.flac"},
    "r05":                {True: r"item\r05.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r25.flac"},
    "r06":                {True: r"item\r06.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r26.flac"},
    "r07":                {True: r"item\r07.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r27.flac"},
    "r08":                {True: r"item\r08.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r28.flac"},
    "r09":                {True: r"item\r09.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r29.flac"},
    "r10":                {True: r"item\r10.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r30.flac"},
    "r11":                {True: r"item\r11.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r31.flac"},
    "r12":                {True: r"item\r12.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r32.flac"},
    "r13":                {True: r"item\r13.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r33.flac"},
    "r14":                {True: r"item\r14.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r24.flac"},
    "r15":                {True: r"item\r15.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r25.flac"},
    "r16":                {True: r"item\r16.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r26.flac"},
    "r17":                {True: r"item\r17.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r27.flac"},
    "r18":                {True: r"item\r18.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r28.flac"},
    "r19":                {True: r"item\r19.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r29.flac"},
    "r20":                {True: r"item\r20.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r30.flac"},
    "r21":                {True: r"item\r21.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r31.flac"},
    "r22":                {True: r"item\r22.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r32.flac"},
    "r23":                {True: r"item\r23.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r33.flac"},
    "r24":                {True: r"item\r24.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r24.flac"},
    "r25":                {True: r"item\r25.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r25.flac"},
    "r26":                {True: r"item\r26.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r26.flac"},
    "r27":                {True: r"item\r27.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r27.flac"},
    "r28":                {True: r"item\r28.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r28.flac"},
    "r29":                {True: r"item\r29.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r29.flac"},
    "r30":                {True: r"item\r30.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r30.flac"},
    "r31":                {True: r"item\r31.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r31.flac"},
    "r32":                {True: r"item\r32.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r32.flac"},
    "r33":                {True: r"item\r33.flac",                 False: r"item\item_rune_hd.flac",    "path": "data/hd/global/sfx/item/r33.flac"},
    "rin":                {True: r"item\rin.flac",                 False: r"item\item_ring_hd.flac",    "path": "data/hd/global/sfx/item/rin.flac"},
    "amu":                {True: r"item\amu.flac",                 False: r"item\item_amulet_hd.flac",  "path": "data/hd/global/sfx/item/amu.flac"},
    "jew":                {True: r"item\jew.flac",                 False: r"item\item_jewel_hd.flac",   "path": "data/hd/global/sfx/item/jew.flac"},
    "diadem":             {True: r"item\diadem.flac",              False: r"item\item_helm_hd.flac",    "path": "data/hd/global/sfx/item/diadem.flac"},
    "mephisto_key":       {True: r"item\torch_key.flac",           False: r"item\item_key_hd.flac",     "path": "data/hd/global/sfx/item/mephisto_key.flac"},
    "item_worldstone_shard_hd":                {True: r"item\torch_key.flac",                 False: r"item\item_worldstone_shard_hd.flac",             "path": "data/hd/global/sfx/item/item_worldstone_shard_hd.flac"},
    "item_worldstone_shard_hd":                {True: r"item\torch_key.flac",                 False: r"item\item_worldstone_shard_hd.flac",             "path": "data/hd/global/sfx/item/item_worldstone_shard_hd.flac"},
    "item_worldstone_shard_hd":                {True: r"item\torch_key.flac",                 False: r"item\item_worldstone_shard_hd.flac",             "path": "data/hd/global/sfx/item/item_worldstone_shard_hd.flac"},
    "item_worldstone_shard_hd":                {True: r"item\torch_key.flac",                 False: r"item\item_worldstone_shard_hd.flac",             "path": "data/hd/global/sfx/item/item_worldstone_shard_hd.flac"},
    "item_worldstone_shard_hd":                {True: r"item\torch_key.flac",                 False: r"item\item_worldstone_shard_hd.flac",             "path": "data/hd/global/sfx/item/item_worldstone_shard_hd.flac"},
    
    # Skill
    "enchant_off":        {True: r"skill\enchant_off.flac",        False: r"none.flac",                 "path": "data/hd/global/sfx/skill/enchant_off.flac"},
    "chillingarmor_off":  {True: r"skill\chillingarmor_off.flac",  False: r"none.flac",                 "path": "data/hd/global/sfx/skill/chillingarmor_off.flac"},
    "shout_off":          {True: r"skill\shout_off.flac",          False: r"none.flac",                 "path": "data/hd/global/sfx/skill/shout_off.flac"},
    "energyshield_off":   {True: r"skill\energyshield_off.flac",   False: r"none.flac",                 "path": "data/hd/global/sfx/skill/energyshield_off.flac"},
    "venom_off":          {True: r"skill\venom_off.flac",          False: r"none.flac",                 "path": "data/hd/global/sfx/skill/venom_off.flac"},
    "battleorders_off":   {True: r"skill\battleorders_off.flac",   False: r"none.flac",                 "path": "data/hd/global/sfx/skill/battleorders_off.flac"},
    "battlecommand_off":  {True: r"skill\battlecommand_off.flac",  False: r"none.flac",                 "path": "data/hd/global/sfx/skill/battlecommand_off.flac"},
    "shiverarmor_off":    {True: r"skill\shiverarmor_off.flac",    False: r"none.flac",                 "path": "data/hd/global/sfx/skill/shiverarmor_off.flac"},
    "holyshield_off":     {True: r"skill\holyshield_off.flac",     False: r"none.flac",                 "path": "data/hd/global/sfx/skill/holyshield_off.flac"},
    "cyclonearmor_off":   {True: r"skill\cyclonearmor_off.flac",   False: r"none.flac",                 "path": "data/hd/global/sfx/skill/cyclonearmor_off.flac"},
    "quickness_off":      {True: r"skill\quickness_off.flac",      False: r"none.flac",                 "path": "data/hd/global/sfx/skill/quickness_off.flac"},
    "bladeshield_off":    {True: r"skill\bladeshield_off.flac",    False: r"none.flac",                 "path": "data/hd/global/sfx/skill/bladeshield_off.flac"},
    "wolf_off":           {True: r"skill\wolf_off.flac",           False: r"none.flac",                 "path": "data/hd/global/sfx/skill/wolf_off.flac"},
    "bear_off":           {True: r"skill\bear_off.flac",           False: r"none.flac",                 "path": "data/hd/global/sfx/skill/bear_off.flac"},
    "frozenarmor_off":    {True: r"skill\frozenarmor_off.flac",    False: r"none.flac",                 "path": "data/hd/global/sfx/skill/frozenarmor_off.flac"},
    "bonearmor_off":      {True: r"skill\bonearmor_off.flac",      False: r"none.flac",                 "path": "data/hd/global/sfx/skill/bonearmor_off.flac"},
    "markwolf_off":       {True: r"skill\markwolf_off.flac",       False: r"none.flac",                 "path": "data/hd/global/sfx/skill/markwolf_off.flac"},
    "markbear_off":       {True: r"skill\markbear_off.flac",       False: r"none.flac",                 "path": "data/hd/global/sfx/skill/markbear_off.flac"},
    "fade_off":           {True: r"skill\fade_off.flac",           False: r"none.flac",                 "path": "data/hd/global/sfx/skill/fade_off.flac"},
    "psychicward_off":    {True: r"skill\psychicward_off.flac",           False: r"none.flac",                 "path": "data/hd/global/sfx/skill/psychicward_off.flac"},
    "eldritchblastperiodic_off": {True: r"skill\eldritchblastperiodic_off.flac",           False: r"none.flac",                 "path": "data/hd/global/sfx/skill/eldritchblastperiodic_off.flac"},
    "hexbane_off":        {True: r"skill\hexbane_off.flac",           False: r"none.flac",                 "path": "data/hd/global/sfx/skill/hexbane_off.flac"},
    "hexpurge_off":       {True: r"skill\hexpurge_off.flac",           False: r"none.flac",                 "path": "data/hd/global/sfx/skill/hexpurge_off.flac"},
    "hexsiphon_off":      {True: r"skill\hexsiphon_off.flac",           False: r"none.flac",                 "path": "data/hd/global/sfx/skill/hexsiphon_off.flac"},
    "consume_off":        {True: r"skill\consume_off.flac",           False: r"none.flac",                 "path": "data/hd/global/sfx/skill/consume_off.flac"},
    # Mercenaries
    "guard_death_hd1":    {True: r"monster\rogue\death1_hd.flac",  False: r"monster\guard\monster_guard_death_1_hd.flac",                 "path": ""},
    "guard_death_hd2":    {True: r"monster\rogue\death2_hd.flac",  False: r"monster\guard\monster_guard_death_2_hd.flac",                 "path": ""},
    "guard_death_hd3":    {True: r"monster\rogue\death1_hd.flac",  False: r"monster\guard\monster_guard_death_3_hd.flac",                 "path": ""},
    "guard_hit_hd1":      {True: r"monster\rogue\gethit1_hd.flac", False: r"monster\guard\monster_guard_gethit_1_hd.flac",                 "path": ""},
    "guard_hit_hd2":      {True: r"monster\rogue\gethit2_hd.flac", False: r"monster\guard\monster_guard_gethit_2_hd.flac",                 "path": ""},
    "guard_hit_hd3":      {True: r"monster\rogue\gethit3_hd.flac", False: r"monster\guard\monster_guard_gethit_3_hd.flac",                 "path": ""},
    "guard_hit_hd4":      {True: r"monster\rogue\gethit4_hd.flac", False: r"monster\guard\monster_guard_gethit_4_hd.flac",                 "path": ""},
}

# 魔法詞綴<前/后綴_行號, data>
MAGIC_AFFIXS = {
    # SmallCharm
    "PREFIX_609": {"Name": "Red", "NameStr": "赤紅", "effect": "+1 最小傷害(MIN)", "remark": "小型咒符"},
    "PREFIX_258": {"Name": "Fine", "NameStr": "良質", "effect": "+1~3 最大傷害(MAX), +10~20 準確率(AR)", "remark": "小型咒符"},
    
    "SUFFIX_351": {"Name": "of Vita", "NameStr": "活力之", "effect": "+16~20 生命(Life)", "remark": "小型咒符"},
    "PREFIX_305": {"Name": "Serpent's", "NameStr": "蛟龍", "effect": "+13~17 法力(Mana)", "remark": "小型咒符"},
    
    "PREFIX_324": {"Name": "Shimmering", "NameStr": "閃耀", "effect": "所有抗性(RES) +3~5", "remark": "小型咒符"},
    "SUFFIX_286": {"Name": "of Greed", "NameStr": "貪婪之", "effect": "尋怪物金幣掉落量提高(Gold) 5~10", "remark": "小型咒符"},
    "SUFFIX_293": {"Name": "of Good Luck", "NameStr": "幸運之", "effect": "尋獲魔法物品機率提高(MF) 6~7", "remark": "小型咒符"},
    
    "PREFIX_351": {"Name": "Sapphire", "NameStr": "寶藍", "effect": "冰寒抗性(CR) +10~11", "remark": "小型咒符"},
    "PREFIX_371": {"Name": "Ruby", "NameStr": "寶紅", "effect": "火焰抗性(FR) +10~11", "remark": "小型咒符"},
    "PREFIX_390": {"Name": "Amber", "NameStr": "琥珀", "effect": "電擊抗性(LR) +10~11", "remark": "小型咒符"},
    "PREFIX_410": {"Name": "Emerald", "NameStr": "寶綠", "effect": "毒素抗性(PR) +10~11", "remark": "小型咒符"},

    # RES
    "PREFIX_334": {"Name": "Chromatic", "NameStr": "絢彩", "effect": "所有抗性(RES) +(21~30)%", "remark": "項鏈/頭環"},
    "PREFIX_337": {"Name": "Scintillating", "NameStr": "燦爛", "effect": "所有抗性(RES) +(12~15)%", "remark": "戒指"},
    "PREFIX_357": {"Name": "Sapphire", "NameStr": "寶藍", "effect": "冰寒抗性(CR) +(31~40)%", "remark": "法杖類/鞋子/項鏈/法球/頭環"},
    "PREFIX_376": {"Name": "Ruby", "NameStr": "寶紅", "effect": "火焰抗性(FR) +(31~40)%", "remark": "法杖類/鞋子/項鏈/法球/頭環"},
    "PREFIX_396": {"Name": "Amber", "NameStr": "琥珀", "effect": "電擊抗性(LR) +(31~40)%", "remark": "法杖類/鞋子/項鏈/法球/頭環"},
    "PREFIX_416": {"Name": "Emerald", "NameStr": "寶綠", "effect": "毒素抗性(PR) +(31~40)%", "remark": "法杖類/鞋子/項鏈/法球/頭環"},
    
    # SOCKET
    "PREFIX_423": {"Name": "Artificer's", "NameStr": "工匠", "effect": "鑲孔×3", "remark": "武器/盾牌/頭盔/盔甲/不含投擲類"},
    "PREFIX_424": {"Name": "Jeweler's", "NameStr": "珠寶匠", "effect": "鑲孔×4", "remark": "武器/盾牌/頭盔/盔甲/不含投擲類"},
    
    # AMA
    "PREFIX_563": {"Name": "Valkyrie's", "NameStr": "女武神", "effect": "+2 亞馬遜技能等級", "remark": "項鏈/頭環"},
    "PREFIX_565": {"Name": "Valkyrie's", "NameStr": "女武神", "effect": "+2 亞馬遜技能等級", "remark": "弓弩/標矛"},
    "PREFIX_437": {"Name": "Archer's", "NameStr": "弓箭手", "effect": "+3 弓與弩技能", "remark": "弓弩/手套"},
    "PREFIX_440": {"Name": "Athlete's", "NameStr": "競技", "effect": "+3 被動與魔法技能", "remark": "手套/項鏈/頭環"},
    "PREFIX_443": {"Name": "Lancer's", "NameStr": "長槍手", "effect": "+3 標槍與長矛技能", "remark": "長矛/手套"},

    # SOR
    "PREFIX_577": {"Name": "Arch-Angel's", "NameStr": "大天使", "effect": "+2 魔法使技能等級", "remark": "項鏈/頭環"},
    "PREFIX_579": {"Name": "Arch-Angel's", "NameStr": "大天使", "effect": "+2 魔法使技能等級", "remark": "法杖/法球"},
    "PREFIX_449": {"Name": "Volcanic", "NameStr": "火山", "effect": "+3 火焰技能", "remark": "法杖/法球/項鏈/頭環"},
    "PREFIX_452": {"Name": "Powered", "NameStr": "電能", "effect": "+3 閃電技能", "remark": "法杖/法球/項鏈/頭環"},
    "PREFIX_455": {"Name": "Glacial", "NameStr": "冰河", "effect": "+3 冰寒技能", "remark": "法杖/法球/項鏈/頭環"},
    
    # NEC
    "PREFIX_573": {"Name": "Necromancer's", "NameStr": "死靈法師", "effect": "+2 死靈法師技能等級", "remark": "項鏈/頭環"},
    "PREFIX_575": {"Name": "Necromancer's", "NameStr": "死靈法師", "effect": "+2 死靈法師技能等級", "remark": "短杖/匕首/死靈盾"},
    "PREFIX_461": {"Name": "Accursed", "NameStr": "詛咒", "effect": "+3 詛咒", "remark": "短杖/死靈盾/項鏈/頭環"},
    "PREFIX_464": {"Name": "Venomous", "NameStr": "猛毒", "effect": "+3 毒素與骸骨技能", "remark": "短杖/死靈盾/項鏈/匕首/頭環"},
    "PREFIX_467": {"Name": "Golemlord's", "NameStr": "魔像王", "effect": "+3 召喚技能", "remark": "短杖/死靈盾/項鏈/頭環"},

    # PAL
    "PREFIX_567": {"Name": "Priest's", "NameStr": "牧師", "effect": "+2 聖騎士技能等級", "remark": "項鏈/頭環"},
    "PREFIX_569": {"Name": "Priest's", "NameStr": "牧師", "effect": "+2 聖騎士技能等級", "remark": "權杖/聖騎盾"},
    "PREFIX_571": {"Name": "Priest's", "NameStr": "牧師", "effect": "+2 聖騎士技能等級", "remark": "劍/釘錘/戰錘/盾牌"},
    "PREFIX_473": {"Name": "Rose Branded", "NameStr": "玫瑰烙印", "effect": "+3 戰鬥技能", "remark": "權杖/劍/釘錘/盾牌/聖騎盾"},
    "PREFIX_476": {"Name": "Marshal's", "NameStr": "元帥", "effect": "+3 攻擊靈氣", "remark": "權杖/劍/釘錘/盾牌/聖騎盾"},
    "PREFIX_479": {"Name": "Guardian's", "NameStr": "守護者", "effect": "+3 防禦靈氣", "remark": "盾牌/聖騎盾/項鏈/頭環"},

    # BAR
    "PREFIX_581": {"Name": "Berserker's", "NameStr": "狂暴", "effect": "+2 野蠻人技能等級", "remark": "項鏈/頭環"},
    "PREFIX_583": {"Name": "Berserker's", "NameStr": "狂暴", "effect": "+2 野蠻人技能等級", "remark": "匕首/斧/標矛/棍棒/劍/重錘/釘錘"},
    "PREFIX_585": {"Name": "Berserker's", "NameStr": "狂暴", "effect": "+2 野蠻人技能等級", "remark": "野蠻人頭盔"},
    "PREFIX_485": {"Name": "Master's", "NameStr": "宗師", "effect": "+3 戰鬥技能", "remark": "野蠻人頭盔/武器/頭盔/不含弓弩/法杖類"},
    "PREFIX_488": {"Name": "Furious", "NameStr": "狂怒", "effect": "+3 戰鬥專精", "remark": "野蠻人頭盔/武器/頭盔/不含弓弩/法杖類"},
    "PREFIX_491": {"Name": "Echoing", "NameStr": "回音", "effect": "+3 戰吼", "remark": "野蠻人頭盔/武器/頭盔/不含弓弩/法杖類"},

    # DRU
    "PREFIX_587": {"Name": "Hierophant's", "NameStr": "祭司", "effect": "+2 德魯伊技能等級", "remark": "項鏈/頭環"},
    "PREFIX_589": {"Name": "Hierophant's", "NameStr": "祭司", "effect": "+2 德魯伊技能等級", "remark": "棍棒/德魯伊頭盔"},
    "PREFIX_497": {"Name": "Keeper's", "NameStr": "看管者", "effect": "+3 召喚技能", "remark": "棍棒/德魯伊頭盔/項鏈/頭環"},
    "PREFIX_500": {"Name": "Communal", "NameStr": "獸群", "effect": "+3 變形技能", "remark": "棍棒/德魯伊頭盔/項鏈/頭環"},
    "PREFIX_503": {"Name": "Gaea's", "NameStr": "蓋亞", "effect": "+3 元素技能", "remark": "棍棒/德魯伊頭盔/項鏈/頭環"},

    # ASN
    "PREFIX_591": {"Name": "Witch-hunter's", "NameStr": "女巫獵人", "effect": "+2 刺客技能等級", "remark": "項鏈/頭環"},
    "PREFIX_593": {"Name": "Witch-hunter's", "NameStr": "女巫獵人", "effect": "+2 刺客技能等級", "remark": "爪"},
    "PREFIX_509": {"Name": "Cunning", "NameStr": "狡猾", "effect": "+3 陷阱技能", "remark": "爪/項鏈/頭環"},
    "PREFIX_512": {"Name": "Shadow", "NameStr": "暗影分身", "effect": "+3 暗影修行技能", "remark": "爪/項鏈/頭盔/頭環"},
    "PREFIX_515": {"Name": "Kenshi's", "NameStr": "劍士", "effect": "+3 武學技藝", "remark": "爪/項鏈/手套/頭環"},

    # WAR
    "PREFIX_715": {"Name": "Arch-Devil's", "NameStr": "大妖鬼", "effect": "+2 術士技能等級", "remark": "項鏈/頭環"},
    "PREFIX_717": {"Name": "Arch-Devil's", "NameStr": "大妖鬼", "effect": "+2 術士技能等級", "remark": "匕首/魔典"},
    "PREFIX_707": {"Name": "Torrid", "NameStr": "熾熱", "effect": "+3 混沌技能", "remark": "匕首/魔典/項鏈/頭環"},
    "PREFIX_710": {"Name": "Forbidden", "NameStr": "封禁", "effect": "+3 邪異技能", "remark": "匕首/魔典/項鏈/劍/頭環/不含飛刀"},
    "PREFIX_713": {"Name": "Malevolent", "NameStr": "惡毒", "effect": "+3 惡魔技能", "remark": "匕首/魔典/項鏈/頭環"},

    "SUFFIX_171": {"Name": "of Quickness", "NameStr": "快速之", "effect": "攻擊速度(IAS) +40%", "remark":"近戰武器/不含短杖/不含法杖/不含法球"},
    "SUFFIX_170": {"Name": "of Swiftness", "NameStr": "迅捷之", "effect": "攻擊速度(IAS) +30%", "remark":"近戰武器/不含短杖/不含法杖/不含法球"},
    "SUFFIX_172": {"Name": "of Alacrity", "NameStr": "輕快之", "effect": "攻擊速度(IAS) +20%", "remark":"手套"},
    "SUFFIX_175": {"Name": "of Deflecting", "NameStr": "偏折之", "effect": "格擋幾率(CTB) +20% 格擋速度(FBR) +30%", "remark":"盾"},
    "SUFFIX_177": {"Name": "of the Magus", "NameStr": "魔導師之", "effect": "快速的施法速度(FCR) +20%", "remark":"法杖類/法球/頭環/不含權杖"},
    "SUFFIX_400": {"Name": "of Acceleration", "NameStr": "加速之", "effect": "跑步/行走速度(FRW) +40%", "remark":"鞋子"},
    "SUFFIX_399": {"Name": "of Traveling", "NameStr": "運輸之", "effect": "跑步/行走速度(FRW) +30%", "remark":"鞋子"},
    "SUFFIX_322": {"Name": "of the Whale", "NameStr": "巨鯨之", "effect": "生命(Life) +(81~100)", "remark":"盔甲/腰帶/項鏈/蠻子頭/頭環"},
    "SUFFIX_359": {"Name": "of the Lamprey", "NameStr": "八目鰻之", "effect": "擊中生命偷取(LL) +(7~8)%", "remark":"戒指/頭環"},
    "SUFFIX_534": {"Name": "of Teleportation", "NameStr": "傳送之", "effect": "傳送聚氣 6級 52次", "remark":"法杖/法球"},
    "SUFFIX_535": {"Name": "of Teleportation", "NameStr": "傳送之", "effect": "傳送聚氣 3級 27次", "remark":"項鏈/頭環"},
    "SUFFIX_596": {"Name": "of Lower Resistance", "NameStr": "降低抗性之", "effect": "降低抵抗聚氣 3級 82次", "remark":"短杖/匕首/死靈盾"},
}
# 魔法词缀染色<前/后缀_行号, 颜色>
MAGIC_AFFIXS_COLOR = {
    "PREFIX_351": "dblu",# CR
    "PREFIX_371": "dred",# FR
    "PREFIX_390": "lyel",# LR
    "PREFIX_410": "lgrn",# PR
    "PREFIX_324": "lpur",# Res

    "PREFIX_609": "whit",# Min
    "PREFIX_258": "whit",# Max
    "SUFFIX_351": "blac",# Life
    "PREFIX_305": "blac",# Mana
    "SUFFIX_286": "blac",# Gold
    "SUFFIX_293": "blac",# MF
    
}


# 技能LOGO<技能Key, 技能对象>
SKILL_LOGO = {
    # 影散
    "Skillname268": { 
        "class": "assas", 
        "position": {
            "x": 126.00, 
            "y": 100.00, 
            "z": 126.00
        }, 
        "files": [
            "data/hd/overlays/assassin/fade.json",
        ]
    },
    # 速度爆發
    "Skillname259": {
        "class": "assas", 
        "position": {
            "x": 126.00, 
            "y": 100.00, 
            "z": 126.00
        }, 
        "files": [
            "data/hd/overlays/assassin/quickness.json",
        ]
    },
    # 寒冰刃
    "Skillname275": {
        "class": "assas", 
        "position": {
            "x": 127.50, 
            "y":  96.00, 
            "z": 124.50
        }, 
        "files": [
            "data/hd/overlays/common/progressive_cold_1.json", 
            "data/hd/overlays/common/progressive_cold_2.json", 
            "data/hd/overlays/common/progressive_cold_3.json",
        ]
    },
    # 猛虎擊
    "Skillname255": {
        "class": "assas", 
        "position": {
            "x": 129.00, 
            "y":  96.00, 
            "z": 123.00
        }, 
        "files": [
            "data/hd/overlays/common/progressive_damage_1.json",
            "data/hd/overlays/common/progressive_damage_2.json",
            "data/hd/overlays/common/progressive_damage_3.json",
        ]
    },
    # 烈火拳
    "Skillname260": {
        "class": "assas", 
        "position": {
            "x": 123.00, 
            "y": 100.00, 
            "z": 129.00
        }, 
        "files": [
            "data/hd/overlays/common/progressive_fire_1.json", 
            "data/hd/overlays/common/progressive_fire_2.json", 
            "data/hd/overlays/common/progressive_fire_3.json"
        ]
    },
    # 雷電爪
    "Skillname270": {
        "class": "assas", 
        "position": {
            "x": 124.50, 
            "y":  96.00, 
            "z": 127.50
        }, 
        "files": [
            "data/hd/overlays/common/progressive_lightning_1.json", 
            "data/hd/overlays/common/progressive_lightning_2.json", 
            "data/hd/overlays/common/progressive_lightning_3.json"
        ]
    },
    # 鳳凰擊
    "Skillname281": {
        "class": "assas", 
        "position": {
            "x": 126.00, 
            "y":  96.00, 
            "z": 126.00 
        }, 
        "files": [
            "data/hd/overlays/common/progressive_other_1.json", 
            "data/hd/overlays/common/progressive_other_2.json", 
            "data/hd/overlays/common/progressive_other_3.json", 
        ]
    },
    # 靈蛇擊
    "Skillname266": {
        "class": "assas", 
        "position": {
            "x": 123.00, 
            "y":  96.00, 
            "z": 129.00 
        }, 
        "files": [
            "data/hd/overlays/common/progressive_steal_1.json", 
            "data/hd/overlays/common/progressive_steal_2.json", 
            "data/hd/overlays/common/progressive_steal_3.json", 
        ]
    },
    # 戰鬥指揮
    "skillname155": {
        "class": "barbh", 
        "position": {
            "x": 128.25, 
            "y": 103.00, 
            "z": 123.75 
        }, 
        "files": [
            "data/hd/overlays/common/battlecommand.json", 
        ]
    },
    # 戰鬥命令
    "skillname149": {
        "class": "barbh", 
        "position": {
            "x": 128.25, 
            "y": 103.00, 
            "z": 123.75 
        }, 
        "files": [
            "data/hd/overlays/common/battleorders.json", 
        ]
    },
    # 大吼
    "skillname138": {
        "class": "barbh", 
        "position": {
            "x": 128.25, 
            "y": 103.00, 
            "z": 123.75 
        }, 
        "files": [
            "data/hd/overlays/common/shout.json", 
        ]
    },
    # 狂亂連擊
    "skillname147": {
        "class": "barbh", 
        "position": {
            "x": 124.50, 
            "y": 100.00, 
            "z": 127.50 
        }, 
        "files": [
            "data/hd/overlays/barbarian/frenzy.json", 
        ]
    },
    # 狼之印記
    "SkillnameMetamorphosisWolf": {
        "class": "druid", 
        "position": {
            "x": 127.50, 
            "y": 100.00, 
            "z": 124.50 
        }, 
        "files": [
            "data/hd/overlays/common/impregnated.json", 
        ]
    },
    # 熊之印記
    "SkillItemMetamorphosisBear": {
        "class": "druid", 
        "position": {
            "x": 124.50, 
            "y": 100.00, 
            "z": 127.50 
        }, 
        "files": [
            "data/hd/overlays/common/bloodlust_state.json", 
        ]
    },
    # 氣旋護甲
    "Skillname236": {
        "class": "druid", 
        "position": {
            "x": 126.00, 
            "y": 100.00, 
            "z": 126.00 
        }, 
        "files": [
            "data/hd/overlays/druid/cyclonearmor_1back.json", 
        ]
    },
    # 野性狂暴
    "Skillname233": {
        "class": "druid", 
        "position": {
            "x": 129.00, 
            "y": 100.00, 
            "z": 123.00 
        }, 
        "files": [
            "data/hd/overlays/druid/feralrage_1.json", 
            "data/hd/overlays/druid/feralrage_2.json", 
            "data/hd/overlays/druid/feralrage_3.json", 
            "data/hd/overlays/druid/feralrage_4.json", 
            "data/hd/overlays/druid/feralrage_5.json", 
        ]
    },
    # 附魔
    "skillname52": {
        "class": "sorce", 
        "position": {
            "x": 123.75, 
            "y": 102.50, 
            "z": 128.25 
        }, 
        "files": [
            "data/hd/overlays/sorceress/enchant.json", 
        ]
    },
    # 雷電風暴
    "skillname57": {
        "class": "sorce", 
        "position": {
            "x": 124.50, 
            "y": 100.00, 
            "z": 127.50 
        }, 
        "files": [
            "data/hd/overlays/sorceress/thunderstormback.json", 
        ]
    },
    # 冰封甲
    "skillname40": {
        "class": "sorce", 
        "position": {
            "x": 126.00, 
            "y": 100.00, 
            "z": 126.00 
        }, 
        "files": [
            "data/hd/overlays/sorceress/chillarmor.json", 
        ]
    },
    # 碎冰甲
    "skillname50": {
        "class": "sorce", 
        "position": {
            "x": 126.00, 
            "y": 100.00, 
            "z": 126.00 
        }, 
        "files": [
            "data/hd/overlays/sorceress/shiverarmor.json", 
        ]
    },
    # 寒冰甲
    "skillname60": {
        "class": "sorce", 
        "position": {
            "x": 126.00, 
            "y": 100.00, 
            "z": 126.00 
        }, 
        "files": [
            "data/hd/overlays/sorceress/frozenarmor.json", 
        ]
    },
    # 能量護盾
    "skillname58": {
        "class": "sorce", 
        "position": {
            "x": 127.50, 
            "y": 100.00, 
            "z": 124.50 
        }, 
        "files": [
            "data/hd/overlays/sorceress/energyshield.json", 
        ]
    },
    # 骸骨護甲
    "skillname68": {
        "class": "necro", 
        "position": {
            "x": 126.00, 
            "y": 100.00, 
            "z": 126.00 
        }, 
        "files": [
            "data/hd/overlays/necro/bonearmor_front.json", 
        ]
    },
    # 邪異轟擊
    "EldritchBlastName": {
        "class": "warlo", 
        "position": {
            "x": 129.00, 
            "y": 100.00, 
            "z": 123.00 
        }, 
        "files": [
            "data/hd/overlays/warlock/eldritchblastperiodic.json", 
        ]
    },
    # 邪咒：災禍
    "BaneHexAN": {
        "class": "warlo", 
        "position": {
            "x": 124.50, 
            "y": 100.00, 
            "z": 127.50 
        }, 
        "files": [
            "data/hd/overlays/warlock/hex_bane.json", 
        ]
    },
    # 邪咒：消滅
    "PurgeHexName": {
        "class": "warlo", 
        "position": {
            "x": 124.50, 
            "y": 100.00, 
            "z": 127.50 
        }, 
        "files": [
            "data/hd/overlays/warlock/hex_purge.json", 
        ]
    },
    # 邪咒：虹吸
    "SiphonHexName": {
        "class": "warlo", 
        "position": {
            "x": 124.50, 
            "y": 100.00, 
            "z": 127.50 
        }, 
        "files": [
            "data/hd/overlays/warlock/hex_siphon.json", 
        ]
    },
    # 靈能護盾
    "PsychicWardName": {
        "class": "warlo", 
        "position": {
            "x": 126.00, 
            "y": 100.00, 
            "z": 126.00 
        }, 
        "files": [
            "data/hd/overlays/warlock/psychicward.json", 
        ]
    },
    # 吞噬
    "ConsumeName": {
        "class": "warlo", 
        "position": {
            "x": 127.50, 
            "y": 100.00, 
            "z": 124.50 
        }, 
        "files": [
            "data/hd/overlays/warlock/warlockconsume.json", 
        ]
    },
}

# MONSTATS.TXT 配置
MONSTATS_CONFIG = {
    "arach1": "Arach",
    "arach2": "SandFisher",
    "arach3": "PoisonSpinner",
    "arach4": "FlameSpider",
    "arach5": "SpiderMagus",
    "arach6": "Arach",
    "arach7": "Arach",
    "baboon1": "DuneBeast",
    "baboon2": "RockDweller",
    "baboon3": "JungleHunter",
    "baboon4": "DoomApe",
    "baboon5": "TempleGuard",
    "baboon6": "NightMarauder",
    "baboon7": "TempleGuard",
    "baboon8": "TempleGuard",
    "batdemon1": "DesertWing",
    "batdemon2": "Fiend",
    "batdemon3": "Gloombat",
    "batdemon4": "BloodDiver",
    "batdemon5": "DarkFamiliar",
    "batdemon6": "Gloombat",
    "batdemon7": "Fiend",
    "bighead1": "Afflicted",
    "bighead10": "Damned",
    "bighead2": "Tainted",
    "bighead3": "Misshapen",
    "bighead4": "Disfigured",
    "bighead5": "Damned",
    "bighead6": "Afflicted",
    "bighead7": "Tainted",
    "bighead8": "Misshapen",
    "bighead9": "Disfigured",
    "bloodlord1": "Blood Lord1",
    "bloodlord2": "Blood Lord2",
    "bloodlord3": "Blood Lord3",
    "bloodlord4": "Blood Lord4",
    "bloodlord5": "Blood Lord5",
    "bloodlord6": "Blood Lord1",
    "bloodlord7": "Blood Lord4",
    "blunderbore1": "Blunderbore",
    "blunderbore2": "Gorbelly",
    "blunderbore3": "Mauler",
    "blunderbore4": "Urdar",
    "blunderbore5": "Blunderbore",
    "blunderbore6": "Mauler",
    "bonefetish1": "Undead RatMan",
    "bonefetish2": "Undead Fetish",
    "bonefetish3": "Undead Flayer",
    "bonefetish4": "Undead SoulKiller",
    "bonefetish5": "Undead StygianDoll",
    "bonefetish6": "Undead StygianDoll",
    "bonefetish7": "Undead SoulKiller",
    "brute1": "GargantuanBeast",
    "brute2": "Brute",
    "brute3": "Yeti",
    "brute4": "Crusher",
    "brute5": "WailingBeast",
    "cantor1": "Sexton",
    "cantor2": "Cantor",
    "cantor3": "Heirophant",
    "cantor4": "Heirophant",
    "cantor5": "Heirophant",
    "cantor6": "Heirophant",
    "catapult1": "CatapultS",
    "catapult2": "CatapultE",
    "catapult3": "CatapultSiege",
    "catapult4": "CatapultW",
    "catapultspotter1": "Catapult Spotter S",
    "catapultspotter2": "Catapult Spotter E",
    "catapultspotter3": "Catapult Spotter Siege",
    "catapultspotter4": "Catapult Spotter W",
    "clawviper1": "TombViper",
    "clawviper10": "SerpentMagus",
    "clawviper2": "ClawViper",
    "clawviper3": "Salamander",
    "clawviper4": "PitViper",
    "clawviper5": "SerpentMagus",
    "clawviper6": "ClawViper",
    "clawviper7": "PitViper",
    "clawviper8": "Salamander",
    "clawviper9": "TombViper",
    "corruptrogue1": "DarkHunter",
    "corruptrogue2": "VileHunter",
    "corruptrogue3": "DarkStalker",
    "corruptrogue4": "BlackRogue",
    "corruptrogue5": "FleshHunter",
    "corruptrogue6": "FleshHunter",
    "cowking": "Hell Bovine",
    "cr_archer1": "DarkRanger",
    "cr_archer2": "VileArcher",
    "cr_archer3": "DarkArcher",
    "cr_archer4": "BlackArcher",
    "cr_archer5": "FleshArcher",
    "cr_archer6": "VileArcher",
    "cr_archer7": "DarkArcher",
    "cr_archer8": "DarkArcher",
    "cr_lancer1": "DarkSpearwoman",
    "cr_lancer2": "VileLancer",
    "cr_lancer3": "DarkLancer",
    "cr_lancer4": "BlackLancer",
    "cr_lancer5": "FleshLancer",
    "cr_lancer6": "VileLancer",
    "cr_lancer7": "DarkLancer",
    "cr_lancer8": "BlackLancer",
    "cr_lancer9": "BlackLancer",
    "crownest1": "FoulCrowNest",
    "crownest2": "BloodHawkNest",
    "crownest3": "BlackVultureNest",
    "crownest4": "CloudStalkerNest",
    "darkelder": "PlagueBearer",
    "deathmauler1": "Death Mauler1",
    "deathmauler2": "Death Mauler2",
    "deathmauler3": "Death Mauler3",
    "deathmauler4": "Death Mauler4",
    "deathmauler5": "Death Mauler5",
    "deathmauler6": "Death Mauler1",
    "dkfig1": "DoomKnight",
    "dkfig2": "DoomKnight",
    "dkmag1": "OblivionKnight",
    "dkmag2": "OblivionKnight",
    "dkmag3": "OblivionKnight",
    "doomknight1": "DoomKnight",
    "doomknight2": "AbyssKnight",
    "doomknight3": "OblivionKnight",
    "fallen1": "Fallen",
    "fallen2": "Carver",
    "fallen3": "Devilkin",
    "fallen4": "DarkOne",
    "fallen5": "WarpedFallen",
    "fallen6": "Carver",
    "fallen7": "Devilkin",
    "fallen8": "DarkOne",
    "fallenshaman1": "FallenShaman",
    "fallenshaman2": "CarverShaman",
    "fallenshaman3": "DevilkinShaman",
    "fallenshaman4": "DarkShaman",
    "fallenshaman5": "WarpedShaman",
    "fallenshaman6": "CarverShaman",
    "fallenshaman7": "DevilkinShaman",
    "fallenshaman8": "DarkShaman",
    "fetish1": "RatMan",
    "fetish11": "RatMan",
    "fetish2": "Fetish",
    "fetish3": "Flayer",
    "fetish4": "SoulKiller",
    "fetish5": "StygianDoll",
    "fetish6": "Flayer",
    "fetish7": "StygianDoll",
    "fetish8": "SoulKiller",
    "fetishblow1": "RatMan",
    "fetishblow2": "Fetish",
    "fetishblow3": "Flayer",
    "fetishblow4": "SoulKiller",
    "fetishblow5": "StygianDoll",
    "fetishblow6": "Flayer",
    "fetishblow7": "StygianDoll",
    "fetishblow8": "SoulKiller",
    "fetishshaman1": "RatManShaman",
    "fetishshaman2": "FetishShaman",
    "fetishshaman3": "FlayerShaman",
    "fetishshaman4": "SoulKillerShaman",
    "fetishshaman5": "StygianDollShaman",
    "fetishshaman6": "FlayerShaman",
    "fetishshaman7": "StygianDollShaman",
    "fetishshaman8": "SoulKillerShaman",
    "fingermage1": "Groper",
    "fingermage2": "Strangler",
    "fingermage3": "StormCaster",
    "fingermage4": "Strangler",
    "fingermage5": "StormCaster",
    "flyingscimitar": "FlyingScimitar",
    "foulcrow1": "FoulCrow",
    "foulcrow2": "BloodHawk",
    "foulcrow3": "BlackRaptor",
    "foulcrow4": "CloudStalker",
    "foulcrow5": "FoulCrow",
    "foulcrow6": "BloodHawk",
    "foulcrow7": "BlackRaptor",
    "foulcrow8": "CloudStalker",
    "frogdemon1": "Swamp Dweller",
    "frogdemon2": "Bog Creature",
    "frogdemon3": "Slime Prince",
    "frozenhorror1": "Frozen Horror1",
    "frozenhorror2": "Frozen Horror2",
    "frozenhorror3": "Frozen Horror3",
    "frozenhorror4": "Frozen Horror4",
    "frozenhorror5": "Frozen Horror5",
    "gargoyletrap": "GargoyleTrap",
    "goatman1": "MoonClan",
    "goatman10": "DeathClan",
    "goatman2": "NightClan",
    "goatman3": "BloodClan",
    "goatman4": "HellClan",
    "goatman5": "DeathClan",
    "goatman6": "MoonClan",
    "goatman7": "NightClan",
    "goatman8": "HellClan",
    "goatman9": "BloodClan",
    "hellbovine": "Hell Bovine",
    "imp1": "Imp1",
    "imp2": "Imp2",
    "imp3": "Imp3",
    "imp4": "Imp4",
    "imp5": "Imp5",
    "imp6": "Imp1",
    "imp7": "Imp4",
    "imp8": "Imp4",
    "maggot": "Maggot",
    "maggotbaby1": "SandMaggotYoung",
    "maggotbaby2": "RockWormYoung",
    "maggotbaby3": "DevourerYoung",
    "maggotbaby4": "GiantLampreyYoung",
    "maggotbaby5": "WorldKillerYoung",
    "maggotbaby6": "WorldKillerYoung",
    "maggotegg1": "SandMaggotEgg",
    "maggotegg2": "RockWormEgg",
    "maggotegg3": "DevourerEgg",
    "maggotegg4": "GiantLampreyEgg",
    "maggotegg5": "WorldKillerEgg",
    "maggotegg6": "WorldKillerEgg",
    "maggotqueen1": "SandMaggotQueen",
    "maggotqueen2": "RockWormQueen",
    "maggotqueen3": "DevourerQueen",
    "maggotqueen4": "GiantLampreyQueen",
    "maggotqueen5": "WorldKillerQueen",
    "megademon1": "Balrog",
    "megademon2": "PitLord",
    "megademon3": "VenomLord",
    "megademon4": "Balrog",
    "megademon5": "PitLord",
    "megademon6": "PitLord",
    "minion1": "Minionexp",
    "minion10": "HellSpawn",
    "minion11": "GreaterHellSpawn",
    "minion2": "Slayerexp",
    "minion3": "IceBoar",
    "minion4": "FireBoar",
    "minion5": "HellSpawn",
    "minion6": "IceSpawn",
    "minion7": "GreaterHellSpawn",
    "minion8": "GreaterIceSpawn",
    "minion9": "Slayerexp",
    "mosquito1": "Sucker",
    "mosquito2": "Feeder",
    "mosquito3": "BloodHook",
    "mosquito4": "BloodWing",
    "mummy1": "DriedCorpse",
    "mummy2": "Decayed",
    "mummy3": "Embalmed",
    "mummy4": "PreservedDead",
    "mummy5": "Cadaver",
    "mummy6": "Cadaver",
    "overseer1": "OverSeer",
    "overseer2": "Lasher",
    "overseer3": "OverLord",
    "overseer4": "BloodBoss",
    "overseer5": "HellWhip",
    "overseer6": "HellWhip",
    "pantherwoman1": "Huntress",
    "pantherwoman2": "SaberCat",
    "pantherwoman3": "NightTiger",
    "pantherwoman4": "HellCat",
    "pantherwoman5": "Huntress",
    "pantherwoman6": "SaberCat",
    "putriddefiler1": "Putrid Defiler1",
    "putriddefiler2": "Putrid Defiler2",
    "putriddefiler3": "Putrid Defiler3",
    "putriddefiler4": "Putrid Defiler4",
    "putriddefiler5": "Putrid Defiler5",
    "quillbear1": "QuillBear",
    "quillbear2": "SpikeGiant",
    "quillbear3": "ThornBrute",
    "quillbear4": "RazorBeast",
    "quillbear5": "GiantUrchin",
    "quillrat1": "QuillRat",
    "quillrat2": "SpikeFiend",
    "quillrat3": "ThornBeast",
    "quillrat4": "RazorSpine",
    "quillrat5": "JungleUrchin",
    "quillrat6": "QuillRat",
    "quillrat7": "SpikeFiend",
    "quillrat8": "RazorSpine",
    "reanimatedhorde1": "RotWalker",
    "reanimatedhorde2": "ReanimatedHorde",
    "reanimatedhorde3": "ProwlingDead",
    "reanimatedhorde4": "UnholyCorpse",
    "reanimatedhorde5": "DefiledWarrior",
    "reanimatedhorde6": "UnholyCorpse",
    "regurgitator1": "Corpulent",
    "regurgitator2": "CorpseSpitter",
    "regurgitator3": "MawFiend",
    "regurgitator4": "MawFiend",
    "sandleaper1": "SandLeaper",
    "sandleaper2": "CaveLeaper",
    "sandleaper3": "TombCreeper",
    "sandleaper4": "TreeLurker",
    "sandleaper5": "RazorPitDemon",
    "sandleaper6": "CaveLeaper",
    "sandleaper7": "TombCreeper",
    "sandmaggot1": "SandMaggot",
    "sandmaggot2": "RockWorm",
    "sandmaggot3": "Devourer",
    "sandmaggot4": "GiantLamprey",
    "sandmaggot5": "WorldKiller",
    "sandmaggot6": "WorldKiller",
    "sandmaggot7": "WorldKiller",
    "sandraider1": "SandRaider",
    "sandraider10": "Assailant",
    "sandraider2": "Marauder",
    "sandraider3": "Invader",
    "sandraider4": "Infidel",
    "sandraider5": "Assailant",
    "sandraider6": "Marauder",
    "sandraider7": "Infidel",
    "sandraider8": "SandRaider",
    "sandraider9": "Invader",
    "scarab1": "DungSoldier",
    "scarab2": "SandWarrior",
    "scarab3": "Scarab",
    "scarab4": "SteelWeevil",
    "scarab5": "AlbinoRoach",
    "scarab6": "Scarab",
    "scarab7": "SteelWeevil",
    "scarab8": "SteelWeevil",
    "siegebeast1": "Siege Beast",
    "siegebeast2": "CrushBiest",
    "siegebeast3": "BloodBringer",
    "siegebeast4": "GoreBearer",
    "siegebeast5": "DeamonSteed",
    "sk_archer1": "SkeletonArcher",
    "sk_archer10": "HorrorArcher",
    "sk_archer11": "HorrorArcher",
    "sk_archer2": "ReturnedArcher",
    "sk_archer3": "BoneArcher",
    "sk_archer4": "BurningDeadArcher",
    "sk_archer5": "HorrorArcher",
    "sk_archer6": "BurningDeadArcher",
    "sk_archer7": "BoneArcher",
    "sk_archer8": "BurningDeadArcher",
    "sk_archer9": "ReturnedArcher",
    "skeleton1": "Skeleton",
    "skeleton2": "Returned",
    "skeleton3": "BoneWarrior",
    "skeleton4": "BurningDead",
    "skeleton5": "Horror",
    "skeleton6": "BoneWarrior",
    "skeleton7": "Returned",
    "skeleton8": "Returned",
    "skmage_cold1": "ReturnedMage",
    "skmage_cold2": "BoneMage",
    "skmage_cold4": "HorrorMage",
    "skmage_cold5": "BoneMage",
    "skmage_cold6": "BoneMage",
    "skmage_fire1": "ReturnedMage",
    "skmage_fire2": "BoneMage",
    "skmage_fire3": "BurningDeadMage",
    "skmage_fire4": "HorrorMage",
    "skmage_fire5": "ReturnedMage",
    "skmage_fire6": "BurningDeadMage",
    "skmage_fire7": "BurningDeadMage",
    "skmage_ltng1": "ReturnedMage",
    "skmage_ltng2": "BoneMage",
    "skmage_ltng3": "BurningDeadMage",
    "skmage_ltng4": "HorrorMage",
    "skmage_ltng5": "ReturnedMage",
    "skmage_ltng6": "HorrorMage",
    "skmage_ltng7": "HorrorMage",
    "skmage_pois1": "ReturnedMage",
    "skmage_pois2": "BoneMage",
    "skmage_pois3": "BurningDeadMage",
    "skmage_pois4": "HorrorMage",
    "skmage_pois5": "HorrorMage",
    "skmage_pois6": "HorrorMage",
    "skmage_pois7": "HorrorMage",
    "slinger1": "Slinger",
    "slinger2": "SpearCat",
    "slinger3": "NightSlinger",
    "slinger4": "HellSlinger",
    "slinger5": "SpearCat",
    "slinger6": "NightSlinger",
    "slinger7": "Slinger",
    "slinger8": "Slinger",
    "slinger9": "Slinger",
    "snowyeti1": "SnowYeti1",
    "snowyeti2": "SnowYeti2",
    "snowyeti3": "SnowYeti3",
    "snowyeti4": "SnowYeti4",
    "succubus1": "Succubusexp",
    "succubus2": "VileTemptress",
    "succubus3": "StygianHarlot",
    "succubus4": "Hell Temptress",
    "succubus5": "Blood Temptress",
    "succubus6": "Succubusexp",
    "succubus7": "Hell Temptress",
    "succubus8": "Hell Temptress",
    "succubuswitch1": "Dominus",
    "succubuswitch2": "VileWitch",
    "succubuswitch3": "StygianFury",
    "succubuswitch4": "Blood Witch",
    "succubuswitch5": "Hell Witch",
    "succubuswitch6": "Dominus",
    "succubuswitch7": "Hell Witch",
    "succubuswitch8": "VileWitch",
    "succubuswitch9": "VileWitch",
    "suckernest1": "SuckerNest",
    "suckernest2": "FeederNest",
    "suckernest3": "BloodHookNest",
    "suckernest4": "BloodWingNest",
    "suicideminion1": "FanaticMinion",
    "suicideminion2": "BerserkSlayer",
    "suicideminion3": "ConsumedIceBoar",
    "suicideminion4": "ConsumedFireBoar",
    "suicideminion5": "FrenziedHellSpawn",
    "suicideminion6": "FrenziedIceSpawn",
    "suicideminion7": "InsaneHellSpawn",
    "suicideminion8": "InsaneIceSpawn",
    "swarm1": "Itchies",
    "swarm2": "BlackLocusts",
    "swarm3": "PlagueBugs",
    "swarm4": "HellSwarm",
    "swarm5": "HellSwarm",
    "tentacle1": "WaterWatcherLimb",
    "tentacle2": "RiverStalkerLimb",
    "tentacle3": "StygianWatcherLimb",
    "tentaclehead1": "WaterWatcherHead",
    "tentaclehead2": "RiverStalkerHead",
    "tentaclehead3": "StygianWatcherHead",
    "thornhulk1": "ThornedHulk",
    "thornhulk2": "BrambleHulk",
    "thornhulk3": "Thrasher",
    "thornhulk4": "Spikefist",
    "thornhulk5": "ThornedHulk",
    "unraveler1": "HollowOne",
    "unraveler2": "Guardian",
    "unraveler3": "Unraveler",
    "unraveler4": "Horadrim Ancient",
    "unraveler6": "Guardian",
    "unraveler7": "Unraveler",
    "unraveler8": "Horadrim Ancient",
    "unraveler9": "Horadrim Ancient",
    "vampire1": "GhoulLord",
    "vampire2": "NightLord",
    "vampire3": "DarkLord",
    "vampire4": "BloodLord",
    "vampire5": "Banished",
    "vampire6": "BloodLord",
    "vampire7": "GhoulLord",
    "vampire8": "DarkLord",
    "vampire9": "DarkLord",
    "vilechild1": "FleshBeast",
    "vilechild2": "StygianDog",
    "vilechild3": "GrotesqueWyrm",
    "vilechild4": "GrotesqueWyrm",
    "vilechild5": "FleshBeast",
    "vilemother1": "FleshSpawner",
    "vilemother2": "StygianHag",
    "vilemother3": "Grotesque",
    "vilemother4": "Grotesque",
    "vilemother5": "FleshSpawner",
    "vulture1": "CarrionBird",
    "vulture2": "UndeadScavenger",
    "vulture3": "HellBuzzard",
    "vulture4": "WingedNightmare",
    "vulture5": "CarrionBird",
    "willowisp1": "Gloam",
    "willowisp2": "SwampGhost",
    "willowisp3": "BurningSoul",
    "willowisp4": "BlackSoul",
    "willowisp5": "Gloam",
    "willowisp6": "BlackSoul",
    "willowisp7": "BurningSoul",
    "willowisp8": "BurningSoul",
    "wolfrider1": "WolfRider1",
    "wolfrider2": "WolfRider2",
    "wolfrider3": "WolfRider3",
    "wraith1": "Ghost",
    "wraith2": "Wraith",
    "wraith3": "Specter",
    "wraith4": "Apparition",
    "wraith5": "DarkShape",
    "wraith6": "Ghost",
    "wraith7": "Wraith",
    "wraith8": "Specter",
    "wraith9": "Specter",
    "zealot1": "Zakarumite",
    "zealot2": "Faithful",
    "zealot3": "Zealot",
    "zealot4": "Zealot",
    "zealot5": "Zealot",
    "zombie1": "Zombie",
    "zombie2": "HungryDead",
    "zombie3": "Ghoul",
    "zombie4": "DrownedCarcass",
    "zombie5": "PlagueBearer",

}
# MONSTATS.ID 黑名单(重点关注)
MONSTER_BLACKLIST = (
    "andariel",
    "baalcrab",
    "bloodlord1",
    "bloodlord2",
    "bloodlord3",
    "bloodlord4",
    "bloodlord5",
    "bloodlord6",
    "bloodlord7",
    "bonefetish1",
    "bonefetish2",
    "bonefetish3",
    "bonefetish4",
    "bonefetish5",
    "bonefetish6",
    "bonefetish7",
    "cowking",
    "diablo",
    "diabloclone",
    "duriel",
    "hellbovine",
    "hephasto",
    "izual",
    "mephisto",
    "radament",
    "smith",
    "uberandariel",
    "uberbaal",
    "uberdiablo",
    "uberduriel",
    "uberizual",
    "ubermephisto",
    "willowisp1",
    "willowisp2",
    "willowisp3",
    "willowisp4",
    "willowisp5",
    "willowisp6",
    "willowisp7",
    "willowisp8",
)


class Function(Enum):
    ZHCN = "zhCN"
    ZHTW = "zhTW"
    SERVER_GAME_VERSION = "ServerGameVersion"
    BACKGROUND_COLOR = "BackgroundColor"
    ARROW_BOLT_TIPS = "ArrowBoltTips"

    ACT4_WAYPOINT_4 = "Act4Waypoint4"
    ACT4_WAYPOINT_5 = "Act4Waypoint5"
    ACT4_WAYPOINT_6 = "Act4Waypoint6"
    ACT4_WAYPOINT_7 = "Act4Waypoint7"
    ACT4_WAYPOINT_8 = "Act4Waypoint8"
    ACT4_WAYPOINT_9 = "Act4Waypoint9"
    SHOW_ITEMS_SWITCH = "ShowItemsSwitch"
    SHOW_ITEMS_SETTING = "ShowItemsSetting"
    WEAPON_SWAP_SWITCH = "WeaponSwapSwitch"
    WEAPON_SWAP_SETTING = "WeaponSwapSetting"

    CONTROLS_SETTING = "ControlsSetting"
    ESC_SETTING = "EscSetting"
    MINI_CUBE = "MiniCube"
    MINI_BUTTONS = "MiniButtons"
    PORTAL_SKIN = "ProtalSkin"
    HEALTH_MANA_FORMAT = "HealthManaFormat"
    DISABLE_EFFECTS = "DisableEffects"
    ENABLE_POINTER = "EnablePointer"
    WAYPOINT_POINTER = "WayPointPointer"
    MISSION_POINTER = "MissionPointer"
    UPSTAIRS_POINTER = "UpstairsPointer"
    DOWNSTAIRS_POINTER = "DownstairsPointer"
    NEXTAREA_POINTER = "NextareaPointer"
    COMMON_SETTING = "CommonSetting"
    ARROW = "Arrow"
    TELEPORT_SKIN = "TeleportSkin"
    SOR_SETTING = "SorceressSetting"
    NEC_SETTING = "NecromancerSetting"
    PAL_SETTING = "PaladinSetting"
    BAR_SETTING = "BarbarianSetting"
    DRU_SETTING = "DruidSetting"
    ASN_SETTING = "AssassinSetting"
    WAR_SETTING = "WarlockSetting"
    CAIN_SETTING = "CainSetting"
    RES_PANEL = "ResPanel"
    SKILL_OFF_SOUNDS = "SkillOffSounds"
    MERCENARY_SETTING = "MercenarySetting"
    MONSTER_LIGHT = "MonsterLight"
    MONSTER_HEALTH = "MonsterHealth"
    MONSTER_MISSILE = "MonsterMissile"
    HERALD_SETTING = "HeraldSetting"
    MONSTER_COLOR = "MonsterColor"
    MONSTER_AFFIXES = "MonsterAffixes"
    BASE_EFFECTS = "BaseEffects"
    EQIUPMENT_SETTING = "EquipmentSetting"
    AFFIX_EFFECTS = "AffixEffects"
    UNIQUE_EFFECTS = "UniqueEffects"
    SETS_EFFECTS = "SetsEffects"
    UNIQUE_COLOR = "UniqueColor"
    MODEL_EFFECTS = "ModelEffects"
    RUNE_SIZE = "RuneSize"
    ITEM_NOTIFICATION = "ItemNotification"
    MAGIC_ITEM = "MagicItem"
    SKILL_LOGO = "SkillLogo"
    ITEM_RUNE_SETTING1 = "ItemRuneSetting1"
    ITEM_RUNE_SETTING2 = "ItemRuneSetting2"
    RUNE_COLOR = "RuneColor"
    ITEM_NAME_STAR = "ItemNameStar"
    ITEM_FILTER = "ItemFilter"

    # Switch 
    ENV_A3_TRAVINCAL_BLOCK = "EnvTravincalBlock"
    ENV_A4_FORT_BLOCK = "EnvFortBlock"
    ENV_A4_LAVA_BLOCK = "EnvLavaBlock"
    ENV_A4_GATE_BLOCK = "EnvGateBlock"
    ENV_ANIMATION_BLOCK = "EnvAnimationBlock"
    ENV_ELEMENT_HIDE = "EnvElementHide"
    ENV_TOWER_CELLAR_ADD_POINTER = "EnvTowerCellarAddPointer"
    ENV_TOMB_ADD_POINTER = "EnvTombAddPointer"
    ENV_HATE_DURANCE_ADD_POINTER = "EnvHateDuranceAddPointer"
    ENV_WORLD_STONE_ADD_POINTER = "EnvWorldStoneAddPointer"
    ENV_WEATHER_EVENT_TERROR_ZONE = "EnvWeatherEventTerrorZone"
    ENV_VIS_BRIGHTEN = "EnvVisBrighten"

    EXCEL_LEVELS_MONSTER_DRAW = "ExcelLevelsMonsterDraw"
    EXCEL_MONSTATS_AUTOMAP = "ExcelMonstatsAutomap"
    EXCEL_STATES_REMOVE_BODY = "ExcelStatesRemoveBody"

    ITEMS_MODEL_HIDE_HELMET = "ItemsModelHideHelmet"

    LAYOUTS_CHARACTER_SELECT_EXTRA = "LayoutsCharacterSelectExtra"
    LAYOUTS_CHARACTER_STATS_EXTRA = "LayoutsCharacterStatsExtra"
    LAYOUTS_CONTEXTMENU_ZOOMIN = "LayoutsContextmenuZoomin"
    LAYOUTS_HIRELING_INVENTORY_EXTRA = "LayoutsHirelingInventoryExtra"
    LAYOUTS_HOSTILITY_SCALE_UP = "LayoutsHostilityScaleUp"
    LAYOUTS_INVENTORY_ADD_CUBE = "LayoutsInventoryAddCube"
    LAYOUTS_INVENTORY_EXTRA = "LayoutsInventoryExtra"
    LAYOUTS_MAINMENU_QUICKGAME = "LayoutsMainMenuQuickgame"
    LAYOUTS_MAINMENU_EXTRA = "LayoutsMainmenuExtra"
    LAYOUTS_PANEL_BORDER_HIDE = "LayoutsPanelBorderHide"
    LAYOUTS_PARTY_INFO_EXTRA = "LayoutsPartyInfoExtra"
    LAYOUTS_PAUSE_ADD_HELL = "LayoutsPauseAddHell"
    LAYOUTS_VENDOR_EXTRA = "LayoutsVendorExtra"
    
    LOCAL_DATE_FORMAT_TIMESTAMP = "LocalDateFormatTimestamp"
    LOCAL_DIABLO_CLONE_ADD_PROGRESS = "LocalDiabloCloneAddProgress"
    LOCAL_HERALD_ADD_LEVEL = "LocalHeraldAddLevel"
    
    OBJECTS_CHEST_ADD_FLAME = "ObjectsChestAddFlame"
    OBJECTS_ICE_CAVE_EVIL_URN_ADD_LIGHT = "ObjectsIceCaveEvilUrnAddLight"

    SHRINE_EXPERIENCE_EXTRA = "ShrineExperienceExtra"
    SHRINE_GEM_EXTRA = "ShrineGemExtra"
    
    SPRITE_CUBE_TRANSPARENT = "SpriteCubeTransparent"

    TEXTURES_CORNER_SHADOW = "TexturesCornerShadow"

    VFX_MONSTER_DANGER = "VfxMonsterDanger"


class Language(Enum):
    ZHCN = "zhCN"
    BNCN = "bnCN"
    SGCN = "sgCN"
    ZHTW = "zhTW"
    SGTW = "sgTW"
    ENUS = "enUS"


grade_dict = {
    "Normal": "¹",
    "Exceptional": "²",
    "Elite": "³",
    "普": "¹",
    "扩": "²",
    "擴": "²",
    "精": "³",
}


class Operation(Enum):
    RESOTRE = 0
    BACKUP = 1


class Methods(Enum):

    BACKUP_RESOTRE_FILES = auto()
    """备份/还原文件"""

    MODIFY_ITEMS_ORIGINAL_MEPHISTO_KEY = auto()
    """修改 items.json 使用原版火炬钥匙皮肤"""

    MODIFY_ITEMS_ASSET_MEPHISTO_KEY = auto()
    """修改 items.json 使用素材火炬钥匙皮肤"""

    MODIFY_HIRE_EXCEL_MONPET = auto()
    """修改 佣兵Excel参数(monpet.txt)"""

    MODIFY_HIRE_EXCEL_MONSTATS = auto()
    """修改 佣兵Excel参数(monstats.txt)"""

    MODIFY_MINI_BUTTONS_FIELDS = auto()
    """修改 迷你按钮栏"""


# 导出所有需要的符号
__all__ = [
    'Function',
    'Language',
    'grade_dict',
    'Operation',
    'Methods',
    'MUTEX_NAME',
    'ERROR_ALREADY_EXISTS',
    'WM_SHOW_WINDOW',
    'LOCAL_FILES',
    'APP_NAME',
    'APP_VERSION',
    'APP_FULL_NAME',
    'D2R_DATA_VERSION_URL',
    'APP_DATE',
    'APP_SIZE',
    'ASSET_PATH',
    'ITEM_NOTIFICATIONS',
    'RADIO',
    'CHECK',
    'SWITCH',
    'SPIN',
    'TEXT',
    'ARRAY',
    'SELECT',
    'LOCATION',
    'WINDOWS',
    'SEPARATOR',
    'REGION_DOMAIN_MAP',
    'REGION_NAME_MAP',
    'UE01A',
    'SWITCH_ON',
    'SWITCH_OFF',
    'WAYPOINT_DICT',
    'WORD_COLOR',
    'TERROR_ZONE_API',
    'ITEM_BASE',
    'ITEM_MISC',
    'CUSTOM_SOUNDS',
    'MAGIC_AFFIXS',
    'MAGIC_AFFIXS_COLOR',
    'SKILL_LOGO',
    'MONSTATS_CONFIG',
    'MONSTER_BLACKLIST',
    'Assets',
    'METHOD',
    'PARAMS',
    'PREPROCESS_METHOD',
    'APPLY_METHOD',
    'REMOVE_METHOD',
    'GAME_MODEL_APPLY',
    'HIRE_SKIN_APPLY',
    'HIRE_SKIN_REMOVE',
]