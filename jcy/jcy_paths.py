import ctypes
import os
import re
import string
import sys
import winreg
from pathlib import Path
import json
from jcy_constants import *

def get_config_path() -> Path:
    """
    获取配置路径
    - 打包模式: C:/Users/{用户名}/AppData/Local/{APP_NAME}
    - 开发模式: 当前项目 assets 文件夹
    """
    if getattr(sys, 'frozen', False):
        base_dir = Path(os.environ["LOCALAPPDATA"]) / D2R_MOD_JCY
        base_dir.mkdir(parents=True, exist_ok=True)
    else:
        base_dir = Path(__file__).resolve().parent / "assets"
    return base_dir


def get_assets_file(relative_path: str) -> Path:
    """
    获取内置静态资源文件路径
    - 打包模式: PyInstaller 解包到 sys._MEIPASS
    - 开发模式: 项目 assets 文件夹
    """
    if hasattr(sys, "_MEIPASS"):
        base_path = Path(sys._MEIPASS) / "assets"
    else:
        base_path = Path(__file__).resolve().parent / "assets"
    return base_path / relative_path


def get_bin_file(relative_path: str) -> Path:
    """
    获取外部可执行/二进制文件路径
    - 打包模式: PyInstaller 解包到 sys._MEIPASS/bin
    - 开发模式: 项目 bin 文件夹
    """
    if hasattr(sys, "_MEIPASS"):
        base_path = Path(sys._MEIPASS) / "bin"
    else:
        base_path = Path(__file__).resolve().parent / "bin"
    return base_path / relative_path


def get_data_file(relative_path: str) -> Path:
    """
    获取外部可写文件路径（例如 mod 文件）
    - 打包模式: exe 所在目录
    - 开发模式: 当前项目目录
    """
    if getattr(sys, 'frozen', False):
        base_path = Path(sys.executable).parent
    else:
        base_path = Path(__file__).resolve().parent

    return base_path / relative_path


def get_app_dir():
    if getattr(sys, 'frozen', False):
        # PyInstaller 打包后的 exe
        return Path(sys.executable).parent
    else:
        # 源码运行
        return Path(__file__).resolve().parent
    

class MutablePath(os.PathLike):
    """已 import 出去的路径。直接改模块全局变量，其他文件仍拿着旧绑定。"""

    def __init__(self, path):
        self._path = Path(path)

    def set(self, path) -> None:
        self._path = Path(path)

    def get(self) -> Path:
        return self._path

    def __fspath__(self) -> str:
        return os.fspath(self._path)

    def __str__(self) -> str:
        return str(self._path)

    def __repr__(self) -> str:
        return f"MutablePath({self._path!r})"


def check_d2r_exists():
    return classic_d2r_exe() is not None


def classic_d2r_exe() -> Path | None:
    """控制器放在 Mods/jcy 时，上两级就是 D2R.exe。"""
    d2r_path = (get_app_dir() / "../../D2R.exe").resolve()
    if d2r_path.is_file() and d2r_path.name.lower() == "d2r.exe":
        return d2r_path
    return None


def d2r_path_file() -> Path:
    base_dir = Path(os.environ["LOCALAPPDATA"]) / D2R_MOD_JCY
    base_dir.mkdir(parents=True, exist_ok=True)
    return base_dir / D2R_EXE_PATH


def load_saved_d2r_exe() -> Path | None:
    file_path = d2r_path_file()
    if not file_path.is_file():
        return None
    text = file_path.read_text(encoding="utf-8").strip().strip('"')
    return _existing_d2r_exe(text)


def save_d2r_exe(path) -> None:
    d2r_path_file().write_text(str(Path(path)), encoding="utf-8")


def is_jcy_mod(path) -> bool:
    mod_path = Path(path)
    return mod_path.is_dir() and (
        (mod_path / "modinfo.json").is_file() or (mod_path / "data").is_dir()
    )


def game_mod_path(d2r_exe) -> Path:
    return Path(d2r_exe).parent / "mods" / "jcy" / JCY_DOT_MPQ


def local_mod_path() -> Path:
    return get_app_dir() / JCY_DOT_MPQ


def search_d2r_exes() -> list[Path]:
    """在注册表、战网安装记录和常见目录里找 D2R.exe，不扫描整个磁盘。"""
    candidates = []
    candidates.extend(_registry_d2r_exes())
    candidates.extend(_product_db_d2r_exes())
    candidates.extend(_common_d2r_exes())

    found = []
    seen = set()
    for candidate in candidates:
        exe = _existing_d2r_exe(candidate)
        if exe is None:
            continue
        key = os.path.normcase(str(exe))
        if key in seen:
            continue
        seen.add(key)
        found.append(exe)
    return found


def _existing_d2r_exe(path) -> Path | None:
    if not path:
        return None
    try:
        exe = Path(path)
    except (TypeError, ValueError):
        return None
    if exe.name.lower() != "d2r.exe":
        return None
    try:
        if exe.is_file():
            return exe.resolve()
    except OSError:
        return None
    return None


def _is_d2r_display_name(name: str) -> bool:
    folded = name.casefold()
    if "diablo" in folded and "resurrect" in folded:
        return True
    if "暗黑" in name and ("重制" in name or "狱火" in name):
        return True
    return False


def _registry_d2r_exes() -> list[str]:
    roots = [
        (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall"),
        (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall"),
        (winreg.HKEY_CURRENT_USER, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall"),
        (winreg.HKEY_CURRENT_USER, r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall"),
    ]
    found = []
    for hive, subkey in roots:
        try:
            with winreg.OpenKey(hive, subkey) as root:
                count = winreg.QueryInfoKey(root)[0]
                for index in range(count):
                    try:
                        name = winreg.EnumKey(root, index)
                        with winreg.OpenKey(root, name) as key:
                            display_name, _ = winreg.QueryValueEx(key, "DisplayName")
                            if not _is_d2r_display_name(str(display_name)):
                                continue
                            found.extend(_exe_hints_from_uninstall_key(key))
                    except OSError:
                        continue
        except OSError:
            continue
    return found


def _exe_hints_from_uninstall_key(key) -> list[str]:
    hints = []
    for value_name in ("InstallLocation", "DisplayIcon", "InstallSource"):
        try:
            raw, _ = winreg.QueryValueEx(key, value_name)
        except OSError:
            continue
        text = str(raw).strip().strip('"')
        if not text:
            continue
        text = text.split(",")[0].strip().strip('"')
        if text.lower().endswith("d2r.exe"):
            hints.append(text)
        else:
            hints.append(str(Path(text) / "D2R.exe"))
    return hints


def _product_db_d2r_exes() -> list[str]:
    program_data = os.environ.get("PROGRAMDATA", r"C:\ProgramData")
    database = Path(program_data) / "Battle.net" / "Agent" / "product.db"
    try:
        if not database.is_file() or database.stat().st_size > 32 * 1024 * 1024:
            return []
        data = database.read_bytes()
    except OSError:
        return []
    return _exe_paths_in_bytes(data)


def _exe_paths_in_bytes(data: bytes) -> list[str]:
    found = []
    ascii_paths = re.compile(
        rb"[A-Za-z]:\\(?:[^\\\x00-\x1f:*?\"<>|]+\\){0,16}D2R\.exe",
        re.IGNORECASE,
    )
    for match in ascii_paths.finditer(data):
        found.append(match.group(0).decode("ascii"))

    needle = "D2R.exe".encode("utf-16le")
    start = 0
    while True:
        index = data.find(needle, start)
        if index < 0:
            break
        start = index + 2
        begin = max(0, index - 600)
        chunk = data[begin:index + len(needle)]
        if (index - begin) % 2:
            chunk = chunk[1:]
        text = chunk.decode("utf-16le", errors="ignore")
        found.extend(
            re.findall(
                r"[A-Za-z]:\\(?:[^\\:*?\"<>|\r\n]+\\)*D2R\.exe",
                text,
                re.IGNORECASE,
            )
        )
    return found


def _common_d2r_exes() -> list[Path]:
    relative_paths = [
        Path("Diablo II Resurrected") / "D2R.exe",
        Path("Program Files") / "Diablo II Resurrected" / "D2R.exe",
        Path("Program Files (x86)") / "Diablo II Resurrected" / "D2R.exe",
        Path("Games") / "Diablo II Resurrected" / "D2R.exe",
        Path("Battle.net") / "Diablo II Resurrected" / "D2R.exe",
        Path("暗黑破坏神 II 狱火重生") / "D2R.exe",
        Path("暗黑破坏神2 重制版") / "D2R.exe",
    ]
    candidates = []
    for env_name in ("ProgramFiles", "ProgramFiles(x86)"):
        base = os.environ.get(env_name)
        if base:
            candidates.append(Path(base) / "Diablo II Resurrected" / "D2R.exe")

    kernel32 = ctypes.windll.kernel32
    kernel32.GetDriveTypeW.argtypes = [ctypes.c_wchar_p]
    kernel32.GetDriveTypeW.restype = ctypes.c_uint
    bitmask = kernel32.GetLogicalDrives()
    for index, letter in enumerate(string.ascii_uppercase):
        if not bitmask & (1 << index):
            continue
        root = f"{letter}:\\"
        if kernel32.GetDriveTypeW(root) != 3:
            continue
        for relative in relative_paths:
            candidates.append(Path(root) / relative)
    return candidates


# --- 文件名 ---
# 用户配置路径 C:/Users/{用户名}/AppData/Local/D2R_Mod_jcy
D2R_MOD_JCY = "D2R_Mod_jcy"
# MOD目录
JCY_DOT_MPQ = "jcy.mpq"
# 记住的 D2R.exe 路径。放在 AppData，避免写进源码目录
D2R_EXE_PATH = "d2r.exe.path"

# --- 配置文件 ---
# 版本文件
DOT_VERSION = ".version"
# 账号文件
ACCOUNTS_JSON = "accounts.json"
# 素材配置
ASSETS_JSON = "assets.json"
# 用户配置文件
SETTINGS_JSON = "settings.json"
# 恐怖地带文件
TERROR_ZONE_JSON = "terror_zone.json"
# 窗口配置文件
WIN_JSON = "win.json"
# 密钥文件
MACHINE_KEY = ".machine.key"
# --- ASSETS文件 ---
# LOGO
BEAR_ICO = "bear.ico"
# 抖内微信码
DONATE_WECHAT_PNG = 'donate_wechat.png'
# HELP
HELP_PNG = 'help.png'
# Loading
LOADING_GIF = "loading.gif"
# --- BIN文件 ---
# HANDLE64
HANDLE64_EXE = 'handle64.exe'

# --- 文件绝对路径 ---
# 配置路径
CONFIG_PATH = get_config_path()
# 版本文件
VERSION_PATH = CONFIG_PATH / DOT_VERSION
# 账号文件
ACCOUNTS_PATH = CONFIG_PATH / ACCOUNTS_JSON
# 素材配置文件
ASSETS_PATH = CONFIG_PATH / ASSETS_JSON
# 用户配置文件
USER_SETTINGS_PATH = CONFIG_PATH / SETTINGS_JSON
# 恐怖地带文件
TERROR_ZONE_PATH = CONFIG_PATH / TERROR_ZONE_JSON
# 密钥文件
MACHINE_KEY_PATH = CONFIG_PATH / MACHINE_KEY
# 窗口配置文件
WIN_PATH = CONFIG_PATH / WIN_JSON
# LOGO
LOGO_PATH = get_assets_file(BEAR_ICO)
# 抖内微信码
DONATE_WECHAT_PATH = get_assets_file(DONATE_WECHAT_PNG)
# HELP
HELP_PATH = get_assets_file(HELP_PNG)
# Loading
LOADING_PATH = get_assets_file(LOADING_GIF)
# 默认配置文件
DEFAULT_SETTINGS_PATH = get_assets_file(SETTINGS_JSON)
# HANDLE64
HANDLE64_PATH = get_bin_file(HANDLE64_EXE)
# MOD路径。启动后会改成所选游戏的 mods/jcy/jcy.mpq
MOD_PATH = MutablePath(get_data_file(JCY_DOT_MPQ))
# 本次使用的 D2R.exe
D2R_EXE = MutablePath("")


def ensure_appdata_files() -> bool:
    """返回是否执行了初始化"""
    initialized = False
    if not VERSION_PATH.exists():
        VERSION_PATH.write_text(APP_VERSION, encoding='utf-8')
        print(f"[DEBUG] 创建版本文件 {APP_VERSION}")
        initialized = True
    else:
        saved_version = VERSION_PATH.read_text().strip()
        if saved_version != APP_VERSION:
            VERSION_PATH.write_text(APP_VERSION, encoding='utf-8')
            print(f"[DEBUG] 更新版本文件 {saved_version} -> {APP_VERSION}")
            initialized = True
    return initialized


def load_default_config() -> dict:
    """加载默认配置文件(作者版)"""
    with open(DEFAULT_SETTINGS_PATH, 'r', encoding='utf-8') as f:
        return json.load(f)
    

def load_user_config() -> dict:
    """加载用户配置文件"""
    with open(USER_SETTINGS_PATH, 'r', encoding="utf-8") as f:
        return json.load(f);
    

def merge_configs(default: dict, user: dict) -> dict:
    """
    合并配置：
    - 顶级：以 default 为 schema，user 多的删，少的补
    - 非顶级 dict：保留 user 的所有 key，仅补 default 中缺失的
    - user 优先
    """

    def merge(d_def, d_user, *, is_root=False):
        if not isinstance(d_user, dict):
            d_user = {}

        result = {}

        # 1️⃣ default 中的 key：决定“结构”
        for key, def_val in d_def.items():
            user_val = d_user.get(key)

            if isinstance(def_val, dict):
                if isinstance(user_val, dict):
                    # 非顶级：不裁剪 user
                    result[key] = merge(
                        def_val,
                        user_val,
                        is_root=False
                    )
                else:
                    # user 没有 or 类型不对 → 用 default
                    result[key] = def_val
            else:
                # 普通值：user 有就用 user
                result[key] = user_val if key in d_user else def_val

        # 2️⃣ 仅在非 root：保留 user 多出来的 key
        if not is_root:
            for key, val in d_user.items():
                if key not in result:
                    result[key] = val

        return result

    return merge(default, user, is_root=True)

# 导出所有需要的符号
__all__ = [
    'get_config_path',
    'get_assets_file',
    'get_bin_file',
    'get_data_file',

    'D2R_MOD_JCY',
    'JCY_DOT_MPQ',
    'DOT_VERSION',
    'ACCOUNTS_JSON',
    'SETTINGS_JSON',

    'BEAR_ICO',
    'DONATE_WECHAT_PNG',
    'HELP_PNG',
    'HANDLE64_EXE',
    
    'CONFIG_PATH',
    'VERSION_PATH',
    'ACCOUNTS_PATH',
    'USER_SETTINGS_PATH',
    'TERROR_ZONE_PATH',
    'MACHINE_KEY_PATH',
    'WIN_PATH',
    'LOGO_PATH',
    'DONATE_WECHAT_PATH',
    'HELP_PATH',
    'LOADING_PATH',
    'DEFAULT_SETTINGS_PATH',
    'HANDLE64_PATH',
    'MOD_PATH',
    'ASSETS_PATH',
    
    'ensure_appdata_files',
    'load_default_config',
    'load_user_config',
    'merge_configs',
    'check_d2r_exists',
    'classic_d2r_exe',
    'load_saved_d2r_exe',
    'save_d2r_exe',
    'is_jcy_mod',
    'game_mod_path',
    'local_mod_path',
    'search_d2r_exes',
    'D2R_EXE',
    'MutablePath',
]
