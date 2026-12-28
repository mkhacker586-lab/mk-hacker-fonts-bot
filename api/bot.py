import os
import json
import datetime
import urllib.request
import urllib.error
from http.server import BaseHTTPRequestHandler
import telebot
from telebot import types

# ==========================================
# 🚀 M.K HACKER OFFICIAL CONFIG & SYSTEM CORE
# ==========================================
TOKEN = os.environ.get("BOT_TOKEN", "8891413386:AAEmVXJ2CIHZUJtmL-jEWR5VDa8VgIho_CQ")
bot = telebot.TeleBot(TOKEN, threaded=False)

UPSTASH_REDIS_REST_URL = os.environ.get("UPSTASH_REDIS_REST_URL", "").rstrip("/")
UPSTASH_REDIS_REST_TOKEN = os.environ.get("UPSTASH_REDIS_REST_TOKEN", "")

CHANNEL_ID = "-1004404606781"            # Force Subscribe Channel ID
LOG_CHANNEL_ID = -1004320753506         # Data Log Channel ID
BROADCAST_CHANNEL_ID = -1004322168174   # Broadcast Channel ID

CHANNEL_INVITE_LINK = "https://t.me/MK_HACKERR586"
OWNER_CONTACT = "https://t.me/MK_TRADER586"
BRAND_NAME = "😈☠️ 𝗠.𝗞 𝗛𝗔𝗖𝗞𝗘𝗥 ☠️😈"
BOT_NAME = "😈😘么𝐌.𝐊 𝐇𝐀𝐂𝐊𝐄𝐑 𝐅𝐎𝐍𝐓'𝐒 𝐁𝐎𝐓么😘😈"
BOT_USERNAME = "@MK_HACKER_FONTS_BOT"

# ==========================================
# 🪄 CODEX PREMIUM EMOJI IDs
# ==========================================
E_ROCKET = "5188481279963715781"       # [122] Rocket with Blue Window
E_CROWN_VIP = "6217457162348663884"    # [064] VIP Crown (Red Outline)
E_CROWN_TOP = "5217822164362739968"    # [070] TOP Crown
E_FIRE = "5424972470023104089"         # [234] Fire (Style 1)
E_SKULL = "5370842086658546991"        # [110] Skull and Crossbones
E_DEVIL = "5370856741086960948"        # [111] Purple Devil (Smiling)
E_SPARKLES = "5325547803936572038"     # [055] Gold Sparkles
E_STAR_PURP = "5936034468274901264"    # [050] Purple Sparkle Star
E_DIAMOND = "5112075843287385469"      # [001] Blue and White Crystals
E_CHECK_OK = "5206607081334906820"     # [092] Green Tick with Rays
E_CROSS_RED = "5210952531676504517"    # [093] Red Cross (Style 1)
E_SIREN = "5395695537687123235"        # [151] Red Siren
E_LOCK = "5296369303661067030"         # [155] Blue Lock
E_SHIELD = "5251203410396458957"       # [145] Purple Blue Shield
E_MEGAPHONE = "5424818078833715060"    # [146] Orange Megaphone
E_CHAT = "5443038326535759644"         # [169] Chat Bubbles
E_LIGHTNING = "5224607267797606837"    # [162] Red Lightning
E_BOOKMARK = "5222444124698853913"     # [159] Red Bookmark
E_CLIPBOARD = "5197269100878907942"    # [183] Clipboard with Signature
E_GLOBE = "5447410659077661506"        # [161] Blue Globe
E_BOT = "5983534401386976295"          # [182] Purple Bot Icon
E_ARROW_DOWN = "5470177992950946662"   # [178] Pointing Hand Down
E_TROPHY = "5188344996356448758"       # [217] Gold Trophy with Burst
E_WARN_RED = "5420323339723881652"     # [167] Red Warning Triangle
E_MONEY = "5417924076503062111"        # [123] Green Money Bag
E_CALENDAR = "5413879192267805083"     # [190] Calendar
E_BELL = "6264510702329797113"         # [160] Gold Bell (Style 1)
E_PIN = "5397782960512444700"          # [170] Orange Push Pipe / Pin

def ce(emoji_id: str, fallback: str) -> str:
    """Render live Telegram custom emoji with fallback."""
    return f'<tg-emoji emoji-id="{emoji_id}">{fallback}</tg-emoji>'

def h(text: str) -> str:
    """Escape HTML special characters for safe HTML rendering."""
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )

def make_btn(
    text: str,
    style: str = "primary",
    icon_id: str | None = None,
    callback_data: str | None = None,
    url: str | None = None,
) -> types.InlineKeyboardButton:
    """Create a colorful InlineKeyboardButton (primary/success/danger) with custom emoji icon."""
    btn = types.InlineKeyboardButton(text=text, callback_data=callback_data, url=url)
    extra = {}
    if style in ("primary", "success", "danger"):
        extra["style"] = style
    if icon_id:
        extra["icon_custom_emoji_id"] = str(icon_id)
    for k, v in extra.items():
        try:
            setattr(btn, k, v)
        except Exception:
            pass
    if extra:
        orig_to_dict = btn.to_dict
        def _custom_to_dict(_self=btn, _extra=extra, _orig=orig_to_dict):
            d = _orig()
            d.update(_extra)
            return d
        btn.to_dict = _custom_to_dict
    return btn

def get_pkt_now(fmt: str = "%d %b %Y, %I:%M %p") -> str:
    return (datetime.datetime.utcnow() + datetime.timedelta(hours=5)).strftime(fmt)

# ==========================================
# 🗄️ PERMANENT STORAGE (UPSTASH REDIS REST)
# ==========================================
_MEMORY_STORE = {
    "users": {},        # str(user_id) -> dict
    "user_ids": set(),  # set of int user_id
    "bookmarks": {},    # str(user_id) -> list of dicts
    "history": {},      # str(user_id) -> list of dicts
    "counters": {},     # str(key) -> int
}

def redis_cmd(*args):
    """Execute a command against Upstash Redis REST API if configured."""
    if not UPSTASH_REDIS_REST_URL or not UPSTASH_REDIS_REST_TOKEN:
        return None
    try:
        url = UPSTASH_REDIS_REST_URL
        payload = json.dumps(list(args)).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=payload,
            headers={
                "Authorization": f"Bearer {UPSTASH_REDIS_REST_TOKEN}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=6) as resp:
            raw = resp.read().decode("utf-8")
            parsed = json.loads(raw)
            if isinstance(parsed, dict) and "result" in parsed:
                return parsed["result"]
            return parsed
    except Exception as e:
        print(f"Upstash Redis error ({args[0] if args else ''}): {e}")
        return None

def get_next_request_count() -> int:
    res = redis_cmd("INCR", "mk_hacker:counter:request_count")
    if isinstance(res, int):
        if res <= 100:
            redis_cmd("SET", "mk_hacker:counter:request_count", 101)
            return 101
        return res
    current = _MEMORY_STORE["counters"].get("request_count", 100) + 1
    _MEMORY_STORE["counters"]["request_count"] = current
    return current

def save_user_enterprise(user_id: int, username: str, full_name: str):
    uid_str = str(user_id)
    now_pkt = get_pkt_now()

    redis_cmd("SADD", "mk_hacker:all_users", uid_str)

    existing_raw = redis_cmd("GET", f"mk_hacker:user:{uid_str}")
    if existing_raw:
        try:
            u_data = json.loads(existing_raw) if isinstance(existing_raw, str) else existing_raw
            u_data["username"] = username
            u_data["full_name"] = full_name or u_data.get("full_name", "User")
            redis_cmd("SET", f"mk_hacker:user:{uid_str}", json.dumps(u_data))
        except Exception:
            pass
    else:
        u_data = {
            "user_id": user_id,
            "username": username,
            "full_name": full_name or "User",
            "joined_date": now_pkt,
            "vip_status": "ELITE",
            "conversions_count": 0,
        }
        redis_cmd("SET", f"mk_hacker:user:{uid_str}", json.dumps(u_data))

    _MEMORY_STORE["user_ids"].add(user_id)
    if uid_str not in _MEMORY_STORE["users"]:
        _MEMORY_STORE["users"][uid_str] = {
            "user_id": user_id,
            "username": username,
            "full_name": full_name or "User",
            "joined_date": now_pkt,
            "vip_status": "ELITE",
            "conversions_count": 0,
        }
    else:
        _MEMORY_STORE["users"][uid_str]["username"] = username
        _MEMORY_STORE["users"][uid_str]["full_name"] = full_name or _MEMORY_STORE["users"][uid_str]["full_name"]

def log_activity_enterprise(user_id: int, action: str, payload: str):
    uid_str = str(user_id)
    ts = get_pkt_now()
    entry = {"action_type": action, "payload": payload, "timestamp": ts}

    redis_cmd("LPUSH", f"mk_hacker:history:{uid_str}", json.dumps(entry))
    redis_cmd("LTRIM", f"mk_hacker:history:{uid_str}", 0, 49)

    existing_raw = redis_cmd("GET", f"mk_hacker:user:{uid_str}")
    if existing_raw:
        try:
            u_data = json.loads(existing_raw) if isinstance(existing_raw, str) else existing_raw
            u_data["conversions_count"] = int(u_data.get("conversions_count", 0)) + 1
            redis_cmd("SET", f"mk_hacker:user:{uid_str}", json.dumps(u_data))
        except Exception:
            pass

    _MEMORY_STORE["history"].setdefault(uid_str, []).insert(0, entry)
    _MEMORY_STORE["history"][uid_str] = _MEMORY_STORE["history"][uid_str][:50]
    if uid_str in _MEMORY_STORE["users"]:
        _MEMORY_STORE["users"][uid_str]["conversions_count"] = int(_MEMORY_STORE["users"][uid_str].get("conversions_count", 0)) + 1

def get_user_profile_data(user_id: int):
    uid_str = str(user_id)
    existing_raw = redis_cmd("GET", f"mk_hacker:user:{uid_str}")
    if existing_raw:
        try:
            u_data = json.loads(existing_raw) if isinstance(existing_raw, str) else existing_raw
            return (
                u_data.get("joined_date", get_pkt_now()),
                u_data.get("vip_status", "ELITE"),
                int(u_data.get("conversions_count", 0)),
            )
        except Exception:
            pass

    mem_u = _MEMORY_STORE["users"].get(uid_str)
    if mem_u:
        return (
            mem_u.get("joined_date", get_pkt_now()),
            mem_u.get("vip_status", "ELITE"),
            int(mem_u.get("conversions_count", 0)),
        )
    return (get_pkt_now(), "ELITE", 0)

def save_font_bookmark(user_id: int, name: str, text: str):
    uid_str = str(user_id)
    dt = get_pkt_now("%d %b %Y")
    item = {"font_name": name, "sample_text": text, "saved_date": dt}

    redis_cmd("LPUSH", f"mk_hacker:bookmarks:{uid_str}", json.dumps(item))
    redis_cmd("LTRIM", f"mk_hacker:bookmarks:{uid_str}", 0, 29)

    _MEMORY_STORE["bookmarks"].setdefault(uid_str, []).insert(0, item)
    _MEMORY_STORE["bookmarks"][uid_str] = _MEMORY_STORE["bookmarks"][uid_str][:30]

def get_user_bookmarks(user_id: int):
    uid_str = str(user_id)
    rows_raw = redis_cmd("LRANGE", f"mk_hacker:bookmarks:{uid_str}", 0, 14)
    if isinstance(rows_raw, list) and rows_raw:
        out = []
        for r in rows_raw:
            try:
                d = json.loads(r) if isinstance(r, str) else r
                out.append((d.get("font_name", ""), d.get("sample_text", ""), d.get("saved_date", "")))
            except Exception:
                pass
        if out:
            return out

    mem_list = _MEMORY_STORE["bookmarks"].get(uid_str, [])
    return [(d["font_name"], d["sample_text"], d["saved_date"]) for d in mem_list[:15]]

def get_user_history(user_id: int):
    uid_str = str(user_id)
    rows_raw = redis_cmd("LRANGE", f"mk_hacker:history:{uid_str}", 0, 9)
    if isinstance(rows_raw, list) and rows_raw:
        out = []
        for r in rows_raw:
            try:
                d = json.loads(r) if isinstance(r, str) else r
                out.append((d.get("action_type", ""), d.get("payload", ""), d.get("timestamp", "")))
            except Exception:
                pass
        if out:
            return out

    mem_list = _MEMORY_STORE["history"].get(uid_str, [])
    return [(d["action_type"], d["payload"], d["timestamp"]) for d in mem_list[:10]]

def get_all_registered_users():
    uids = set(_MEMORY_STORE["user_ids"])
    members = redis_cmd("SMEMBERS", "mk_hacker:all_users")
    if isinstance(members, list):
        for m in members:
            try:
                uids.add(int(m))
            except Exception:
                pass
    return list(uids)

# ==========================================
# 🎨 COMPLETE 30+ PRO FONTS DICTIONARY
# ==========================================
FONTS = {
    "f1": {"name": "𝐁𝐨𝐥𝐝 𝐒𝐞𝐫𝐢𝐟", "map": {"A": "𝐀", "B": "𝐁", "C": "𝐂", "D": "𝐃", "E": "𝐄", "F": "𝐅", "G": "𝐆", "H": "𝐇", "I": "𝐈", "J": "𝐉", "K": "𝐊", "L": "𝐋", "M": "𝐌", "N": "𝐍", "O": "𝐎", "P": "𝐏", "Q": "𝐐", "R": "𝐑", "S": "𝐒", "T": "𝐓", "U": "𝐔", "V": "𝐕", "W": "𝐖", "X": "𝐗", "Y": "𝐘", "Z": "𝐙", "a": "𝐚", "b": "𝐛", "c": "𝐜", "d": "𝐝", "e": "𝐞", "f": "𝐟", "g": "𝐠", "h": "𝐡", "i": "𝐢", "j": "𝐣", "k": "𝐤", "l": "𝐥", "m": "𝐦", "n": "𝐧", "o": "𝐨", "p": "𝐩", "q": "𝐪", "r": "𝐫", "s": "𝐬", "t": "𝐭", "u": "𝐮", "v": "𝐯", "w": "𝐰", "x": "𝐱", "y": "𝐲", "z": "𝐳", "0": "𝟎", "1": "𝟏", "2": "𝟐", "3": "𝟑", "4": "𝟒", "5": "𝟓", "6": "𝟔", "7": "𝟕", "8": "𝟖", "9": "𝟗"}},
    "f2": {"name": "𝐼𝑡𝑎𝑙𝑖𝑐 𝑆𝑒𝑟𝑖𝑓", "map": {"A": "𝐴", "B": "𝐵", "C": "𝐶", "D": "𝐷", "E": "𝐸", "F": "𝐹", "G": "𝐺", "H": "𝐻", "I": "𝐼", "J": "𝐽", "K": "𝐾", "L": "𝐿", "M": "𝑀", "N": "𝑁", "O": "𝑂", "P": "𝑃", "Q": "𝑄", "R": "𝑅", "S": "𝑆", "T": "𝑇", "U": "𝑈", "V": "𝑉", "W": "𝑊", "X": "𝑋", "Y": "𝑌", "Z": "𝑍", "a": "𝑎", "b": "𝑏", "c": "𝑐", "d": "𝑑", "e": "𝑒", "f": "𝑓", "g": "𝑔", "h": "ℎ", "i": "𝑖", "j": "𝑗", "k": "𝑘", "l": "𝑙", "m": "𝑚", "n": "𝑛", "o": "𝑜", "p": "𝑝", "q": "𝑞", "r": "𝑟", "s": "𝑠", "t": "𝑡", "u": "𝑢", "v": "𝑣", "w": "𝑤", "x": "𝑥", "y": "𝑦", "z": "𝑧", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f3": {"name": "𝘽𝙤𝙡𝙙 𝙄𝙩𝙖𝙡𝙞𝙘", "map": {"A": "𝘼", "B": "𝘽", "C": "𝘾", "D": "𝘿", "E": "𝙀", "F": "𝙁", "G": "𝙂", "H": "𝙃", "I": "𝙄", "J": "𝙅", "K": "𝙆", "L": "𝙇", "M": "𝙈", "N": "𝙉", "O": "𝙊", "P": "𝙋", "Q": "𝙌", "R": "𝙍", "S": "𝙎", "T": "𝙏", "U": "𝙐", "V": "𝙑", "W": "𝙒", "X": "𝓍", "Y": "𝙔", "Z": "𝙕", "a": "𝙖", "b": "𝙗", "c": "𝙘", "d": "𝙙", "e": "𝙚", "f": "𝙛", "g": "𝙜", "h": "𝙝", "i": "𝙞", "j": "𝙟", "k": "𝙠", "l": "𝙡", "m": "𝙢", "n": "𝙣", "o": "𝙤", "p": "𝙥", "q": "𝙦", "r": "𝙧", "s": "𝙨", "t": "𝙩", "u": "𝙪", "v": "𝙫", "w": "𝙬", "x": "𝙭", "y": "𝙮", "z": "𝙯", "0": "𝟬", "1": "𝟭", "2": "𝟮", "3": "𝟯", "4": "𝟰", "5": "𝟱", "6": "𝟲", "7": "𝟳", "8": "𝟴", "9": "𝟵"}},
    "f4": {"name": "𝗔𝗯𝗰 𝗕𝗼𝗹𝗱 𝗦𝗮𝗻𝘀", "map": {"A": "𝗔", "B": "𝗕", "C": "𝗖", "D": "𝗗", "E": "𝗘", "F": "𝗙", "G": "𝗚", "H": "𝗛", "I": "𝗜", "J": "𝗝", "K": "𝗞", "L": "𝗟", "M": "𝗠", "N": "𝗡", "O": "𝗢", "P": "𝗣", "Q": "𝗤", "R": "𝗥", "S": "𝗦", "T": "𝗧", "U": "𝗨", "V": "𝗩", "W": "𝗪", "X": "𝗫", "Y": "𝗬", "Z": "𝗭", "a": "𝗮", "b": "𝗯", "c": "𝗰", "d": "𝗱", "e": "𝗲", "f": "𝗳", "g": "𝗴", "h": "𝗵", "i": "𝗶", "j": "𝗷", "k": "𝗸", "l": "𝗹", "m": "𝗺", "n": "𝗻", "o": "𝗼", "p": "𝗽", "q": "𝗾", "r": "𝗿", "s": "𝘀", "t": "𝘁", "u": "𝘂", "v": "𝘃", "w": "𝘄", "x": "𝘅", "y": "𝘆", "z": "𝘇", "0": "𝟶", "1": "𝟷", "2": "𝟸", "3": "𝟹", "4": "𝟺", "5": "𝟻", "6": "𝟼", "7": "𝟽", "8": "𝟾", "9": "𝟿"}},
    "f5": {"name": "𝘈𝘣𝘤 𝘐𝘵𝘢𝘭𝘪𝘤 𝘚𝘢𝘯𝘴", "map": {"A": "𝘈", "B": "𝘉", "C": "𝘊", "D": "𝘋", "E": "𝘌", "F": "𝘍", "G": "𝘎", "H": "𝘏", "I": "𝘐", "J": "𝘑", "K": "𝘒", "L": "𝘓", "M": "𝘔", "N": "𝘕", "O": "𝘖", "P": "𝘗", "Q": "𝘘", "R": "𝘙", "S": "𝘚", "T": "𝘛", "U": "𝘜", "V": "𝘝", "W": "𝘞", "X": "𝘟", "Y": "𝘠", "Z": "𝘡", "a": "𝘢", "b": "𝘣", "c": "𝘤", "d": "𝘥", "e": "𝘦", "f": "𝘧", "g": "𝘨", "h": "𝘩", "i": "𝘪", "j": "𝘫", "k": "𝘬", "l": "𝘭", "m": "𝘮", "n": "𝘯", "o": "𝘰", "p": "𝘱", "q": "𝘲", "r": "𝘳", "s": "𝘴", "t": "𝘵", "u": "𝘶", "v": "𝘷", "w": "𝘸", "x": "𝘹", "y": "𝘺", "z": "𝘻", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f6": {"name": "𝘼𝙗𝙘 𝘽𝙤𝙡𝙙 𝙄𝙩𝙖𝙡𝙞𝙘", "map": {"A": "𝘼", "B": "𝘽", "C": "𝘾", "D": "𝘿", "E": "𝙀", "F": "𝙁", "G": "𝙂", "H": "𝙃", "I": "𝙄", "J": "𝙅", "K": "𝙆", "L": "𝙇", "M": "𝙈", "N": "𝙉", "O": "𝙊", "P": "𝙋", "Q": "𝙌", "R": "𝙍", "S": "𝙎", "T": "𝙏", "U": "𝙐", "V": "𝙑", "W": "𝙒", "X": "𝓍", "Y": "𝙔", "Z": "𝙕", "a": "𝙖", "b": "𝙗", "c": "𝙘", "d": "𝙙", "e": "𝙚", "f": "𝙛", "g": "𝙜", "h": "𝙝", "i": "𝙞", "j": "𝙟", "k": "𝙠", "l": "𝙡", "m": "𝙢", "n": "𝙣", "o": "𝙤", "p": "𝙥", "q": "𝙦", "r": "𝙧", "s": "𝙨", "t": "𝙩", "u": "𝙪", "v": "𝙫", "w": "𝙬", "x": "𝙭", "y": "𝙮", "z": "𝙯", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f7": {"name": "𝙼𝚘𝚗𝚘𝚜𝚙𝚊𝚌𝚎", "map": {"A": "𝙰", "B": "𝙱", "C": "𝙲", "D": "𝙳", "E": "𝙴", "F": "𝙵", "G": "𝙶", "H": "𝙷", "I": "𝙸", "J": "𝙹", "K": "𝙺", "L": "𝙻", "M": "𝙼", "N": "𝙽", "O": "𝙾", "P": "𝙿", "Q": "𝚀", "R": "𝚁", "S": "𝚂", "T": "𝚃", "U": "𝚄", "V": "𝚅", "W": "𝚆", "X": "𝚇", "Y": "𝚈", "Z": "𝚉", "a": "𝚊", "b": "𝚋", "c": "𝚌", "d": "𝚍", "e": "𝚎", "f": "𝚏", "g": "𝚐", "h": "𝚑", "i": "𝚒", "j": "𝚓", "k": "𝚔", "l": "𝚕", "m": "𝚖", "n": "𝚗", "o": "𝚘", "p": "𝚙", "q": "𝚚", "r": "𝚛", "s": "𝚜", "t": "𝚝", "u": "𝚞", "v": "𝚟", "w": "𝚠", "x": "𝚡", "y": "𝚢", "z": "𝚣", "0": "𝟶", "1": "𝟷", "2": "𝟸", "3": "𝟹", "4": "𝟺", "5": "𝟻", "6": "𝟼", "7": "𝟽", "8": "𝟾", "9": "𝟿"}},
    "f8": {"name": "𝔊𝔬𝔱𝔥𝔦𝔠", "map": {"A": "𝔄", "B": "𝔅", "C": "ℭ", "D": "𝔇", "E": "𝔈", "F": "𝔉", "G": "𝔊", "H": "ℌ", "I": "ℑ", "J": "𝔍", "K": "𝔎", "L": "𝔏", "M": "𝔐", "N": "𝔑", "O": "𝔒", "P": "𝔓", "Q": "𝔔", "R": "ℜ", "S": "𝔖", "T": "𝔗", "U": "𝔘", "V": "𝔙", "W": "𝔚", "X": "𝔛", "Y": "𝔜", "Z": "ℨ", "a": "𝔞", "b": "𝔟", "c": "𝔠", "d": "𝔡", "e": "ⓔ", "f": "𝔣", "g": "ℊ", "h": "𝔥", "i": "𝔦", "j": "𝔧", "k": "𝔨", "l": "ℓ", "m": "𝔪", "n": "𝔫", "o": "𝔬", "p": "𝔭", "q": "𝔮", "r": "𝔯", "s": "𝔰", "t": "𝔱", "u": "𝔲", "v": "𝔳", "w": "𝔴", "x": "𝔵", "y": "𝔶", "z": "𝔷", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f9": {"name": "𝕭𝖔𝖑𝖉 𝕲𝖔𝖙𝔥𝔦ꓮ", "map": {"A": "𝕬", "B": "𝕭", "C": "𝕮", "D": "𝕯", "E": "𝕰", "F": "𝕱", "G": "𝕲", "H": "𝕳", "I": "𝕴", "J": "𝕵", "K": "𝕶", "L": "𝕷", "M": "𝕸", "N": "𝕹", "O": "𝕺", "P": "𝕻", "Q": "𝕼", "R": "𝕽", "S": "𝕾", "T": "𝕿", "U": "𝖀", "V": "𝖁", "W": "𝖂", "X": "𝖃", "Y": "𝕄", "Z": "𝖅", "a": "𝖆", "b": "𝖇", "c": "𝖈", "d": "𝖉", "e": "𝖊", "f": "𝖋", "g": "𝖌", "h": "𝖍", "i": "𝖎", "j": "𝖏", "k": "𝖐", "l": "𝖑", "m": "𝖒", "n": "𝖓", "o": "𝖔", "p": "𝕻", "q": "𝖖", "r": "𝖗", "s": "𝖘", "t": "𝖙", "u": "𝖚", "v": "𝖛", "w": "𝜘", "x": "𝝝", "y": "𝖞", "z": "𝖟", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f10": {"name": "𝒞𝓊𝓇𝓈𝒾𝓋𝑒", "map": {"A": "𝒜", "B": "ℬ", "C": "𝒞", "D": "𝒟", "E": "ℰ", "F": "ℱ", "G": "𝒢", "H": "ℋ", "I": "ℐ", "J": "𝒥", "K": "𝒦", "L": "ℒ", "M": "ℳ", "N": "𝒩", "O": "𝒪", "P": "𝒫", "Q": "𝒬", "R": "ℛ", "S": "𝒮", "T": "𝒯", "U": "𝒰", "V": "𝒱", "W": "𝒲", "X": "𝒳", "Y": "𝒴", "Z": "𝒵", "a": "𝒶", "b": "𝒷", "c": "𝒸", "d": "𝒹", "e": "ℯ", "f": "𝒻", "g": "𝒊", "h": "𝒽", "i": "𝒾", "j": "𝒿", "k": "𝓀", "l": "𝓁", "m": "𝓂", "n": "𝓃", "o": "ℴ", "p": "𝓅", "q": "𝓆", "r": "𝓇", "s": "𝓈", "t": "𝓉", "u": "𝓊", "v": "𝓋", "w": "𝓌", "x": "𝓍", "y": "𝓎", "z": "𝓏", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f11": {"name": "𝓑𝓸𝓵𝓭 𝒞𝓊𝓇𝓈𝒾𝓋𝑒", "map": {"A": "𝓐", "B": "𝓑", "C": "ℭ", "D": "𝓓", "E": "𝓔", "F": "𝓕", "G": "𝓖", "H": "ℋ", "I": "𝓘", "J": "𝓙", "K": "𝓚", "L": "𝓛", "M": "𝓜", "N": "𝓝", "O": "𝓞", "P": "𝓟", "Q": "𝓠", "R": "ℛ", "S": "𝓢", "T": "𝓣", "U": "𝓤", "V": "𝓥", "W": "𝓦", "X": "𝓧", "Y": "𝓨", "Z": "𝓩", "a": "𝓪", "b": "𝓫", "c": "𝓬", "d": "𝓭", "e": "𝓮", "f": "𝓯", "g": "𝓰", "h": "𝓱", "i": "𝓲", "j": "𝓳", "k": "𝓴", "l": "𝓵", "m": "𝓶", "n": "𝓷", "o": "𝓸", "p": "𝓹", "q": "𝓺", "r": "𝓻", "s": "𝓼", "t": "𝓽", "u": "𝓾", "v": "𝓿", "w": "𝔀", "x": "𝔁", "y": "𝔂", "z": "𝔃", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f12": {"name": "🄱🅄🄱🄱🄻🄴 (Filled)", "map": {"A": "🅐", "B": "🅑", "C": "🅒", "D": "🅓", "E": "🅔", "F": "🅕", "G": "🅖", "H": "🅗", "I": "🅘", "J": "🅙", "K": "🅛", "L": "🅜", "M": "🅝", "N": "🅞", "O": "🅟", "P": "🅠", "Q": "🅡", "R": "🅢", "S": "🅣", "T": "🅤", "U": "🅥", "V": "🅦", "W": "🅧", "X": "🅨", "Y": "🅩", "Z": "🅩", "a": "🅐", "b": "🅑", "c": "🅒", "d": "🅓", "e": "🅔", "f": "🅕", "g": "🅖", "h": "🅗", "i": "🅘", "j": "🅙", "k": "🅛", "l": "🅜", "m": "🅝", "n": "🅞", "o": "🅟", "p": "🅠", "q": "🅡", "r": "🅢", "s": "🅣", "t": "🅤", "u": "🅥", "v": "🅦", "w": "🅧", "x": "🅨", "y": "🅩", "z": "🅩", "0": "⓪", "1": "①", "2": "②", "3": "③", "4": "④", "5": "⑤", "6": "⑥", "7": "⑦", "8": "⑧", "9": "⑨"}},
    "f13": {"name": "ⓃⓄⓇⓂⒶⓁ ⒸⒾⓇⒸⓁⒺ", "map": {"A": "Ⓐ", "B": "Ⓑ", "C": "Ⓒ", "D": "Ⓓ", "E": "Ⓔ", "F": "Ⓕ", "G": "Ⓖ", "H": "Ⓗ", "I": "Ⓘ", "J": "Ⓙ", "K": "Ⓚ", "L": "Ⓛ", "M": "Ⓜ", "N": "Ⓝ", "O": "Ⓞ", "P": "Ⓟ", "Q": "Ⓠ", "R": "Ⓡ", "S": "Ⓢ", "T": "Ⓣ", "U": "Ⓤ", "V": "Ⓥ", "W": "Ⓦ", "X": "Ⓧ", "Y": "Ⓨ", "Z": "Ⓩ", "a": "ⓐ", "b": "ⓑ", "c": "ⓒ", "d": "ⓓ", "e": "ⓔ", "f": "ⓕ", "g": "ⓖ", "h": "ⓗ", "i": "ⓘ", "j": "ⓙ", "k": "ⓚ", "l": "ⓛ", "m": "ⓜ", "n": "ⓝ", "o": "ⓞ", "p": "ⓟ", "q": "ⓠ", "r": "ⓡ", "s": "ⓢ", "t": "ⓣ", "u": "ⓤ", "v": "ⓥ", "w": "ⓦ", "x": "ⓧ", "y": "ⓨ", "z": "ⓩ", "0": "⓪", "1": "①", "2": "②", "3": "③", "4": "④", "5": "⑤", "6": "⑥", "7": "⑦", "8": "⑧", "9": "⑨"}},
    "f14": {"name": "𝕾𝗾𝗎𝖺𝗋𝖾", "map": {"A": "🄰", "B": "🄱", "C": "🄲", "D": "🄳", "E": "🄴", "F": "🄵", "G": "🄶", "H": "🄷", "I": "🄸", "J": "🄹", "K": "🄺", "L": "🄻", "M": "🄼", "N": "🄽", "O": "🄾", "P": "🄿", "Q": "🅀", "R": "🅁", "S": "🅂", "T": "🅃", "U": "🅄", "V": "🅅", "W": "🅆", "X": "🅇", "Y": "🅈", "Z": "🅉", "a": "𝖆", "b": "𝖇", "c": "𝖈", "d": "𝖉", "e": "𝖊", "f": "𝖋", "g": "𝖌", "h": "𝖍", "i": "𝖎", "j": "𝖏", "k": "𝖐", "l": "𝖑", "m": "𝖒", "n": "𝖓", "o": "𝖔", "p": "𝕻", "q": "𝖖", "r": "𝖗", "s": "𝖘", "t": "𝖙", "u": "𝖚", "v": "𝖛", "w": "𝜜", "x": "𝝝", "y": "𝖞", "z": "𝖟", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f15": {"name": "Sᴍᴀʟʟ Cᴀps", "map": {"A": "A", "B": "B", "C": "C", "D": "D", "E": "E", "F": "F", "G": "G", "H": "H", "I": "I", "J": "J", "K": "K", "L": "L", "M": "M", "N": "N", "O": "O", "P": "P", "Q": "Q", "R": "R", "S": "S", "T": "T", "U": "U", "V": "V", "W": "W", "X": "X", "Y": "Y", "Z": "Z", "a": "ᵃ", "b": "ᵇ", "c": "ᶜ", "d": "ᵈ", "e": "ᵉ", "f": "ᶠ", "g": "ᵍ", "h": "ʰ", "i": "ᶦ", "j": "ʲ", "k": "ᵏ", "l": "ˡ", "m": "ᵐ", "n": "ⁿ", "o": "ᵒ", "p": "ᵖ", "q": "𐞥", "r": "ʳ", "s": "ˢ", "t": "ᵗ", "u": "ᵘ", "v": "ᵛ", "w": "ʷ", "x": "ˣ", "y": "ʸ", "z": "ᶻ", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f16": {"name": "Superscript", "map": {"A": "ᴬ", "B": "ᴮ", "C": "ᶜ", "D": "ᴰ", "E": "ᴱ", "F": "ᶠ", "G": "ᴳ", "H": "ᴴ", "I": "ᴵ", "J": "ᴶ", "K": "ᴷ", "L": "ᴸ", "M": "ᴹ", "N": "ᴺ", "O": "ᴼ", "P": "ᴾ", "Q": "Q", "R": "ᴿ", "S": "ˢ", "T": "ᵀ", "U": "ᵁ", "V": "ⱽ", "W": "ᵂ", "X": "ˣ", "Y": "ʸ", "Z": "𝒵", "a": "ᵃ", "b": "ᵇ", "c": "ᶜ", "d": "ᵈ", "e": "ᵉ", "f": "ᶠ", "g": "ᵍ", "h": "ʰ", "i": "ᶦ", "j": "ʲ", "k": "ᵏ", "l": "ˡ", "m": "ᵐ", "n": "ⁿ", "o": "ᵒ", "p": "ᵖ", "q": "۹", "r": "ʳ", "s": "ˢ", "t": "ᵗ", "u": "ᵘ", "v": "ᵛ", "w": "ʷ", "x": "ˣ", "y": "ʸ", "z": "ᶻ", "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹"}},
    "f17": {"name": "Upside Down", "map": {"A": "∀", "B": "𐐒", "C": "Ɔ", "D": "◖", "E": "Ǝ", "F": "Ⅎ", "G": "פ", "H": "H", "I": "I", "J": "ſ", "K": "ꓘ", "L": "˥", "M": "W", "N": "N", "O": "O", "P": "Ԁ", "Q": "Ό", "R": "ᴚ", "S": "S", "T": "⊥", "U": "ᑎ", "V": "Ʌ", "W": "M", "X": "X", "Y": "⅄", "Z": "Z", "a": "ɐ", "b": "q", "c": "ɔ", "d": "p", "e": "ǝ", "f": "ɟ", "g": "ƃ", "h": "ɥ", "i": "ᴉ", "j": "ɾ", "k": "ʞ", "l": "l", "m": "ɯ", "n": "u", "o": "o", "p": "d", "q": "b", "r": "ɹ", "s": "s", "t": "ʇ", "u": "n", "v": "ʌ", "w": "ʍ", "x": "x", "y": "ʎ", "z": "z", "0": "0", "1": "⇂", "2": "ↄ", "3": "Ɛ", "4": "ᔭ", "5": "ϛ", "6": "9", "7": "ㄥ", "8": "8", "9": "6"}},
    "f18": {"name": "̶S̶t̶r̶i̶k̶e̶t̶h̶r̶o̶u̶g̶h̶", "map": {"A": "A̶", "B": "B̶", "C": "C̶", "D": "D̶", "E": "E̶", "F": "F̶", "G": "G̶", "H": "H̶", "I": "I̶", "J": "J̶", "K": "K̶", "L": "L̶", "M": "M̶", "N": "N̶", "O": "O̶", "P": "P̶", "Q": "Q̶", "R": "R̶", "S": "S̶", "T": "T̶", "U": "U̶", "V": "V̶", "W": "W̶", "X": "X̶", "Y": "Y̶", "Z": "Z̶", "a": "a̶", "b": "b̶", "c": "c̶", "d": "d̶", "e": "e̶", "f": "f̶", "g": "g̶", "h": "h̶", "i": "i̶", "j": "j̶", "k": "k̶", "l": "l̶", "m": "m̶", "n": "n̶", "o": "o̶", "p": "p̶", "q": "q̶", "r": "r̶", "s": "s̶", "t": "t̶", "u": "u̶", "v": "v̶", "w": "w̶", "x": "x̶", "y": "y̶", "z": "z̶", "0": "0̶", "1": "1̶", "2": "2̶", "3": "3̶", "4": "4̶", "5": "5̶", "6": "6̶", "7": "7̶", "8": "8̶", "9": "9̶"}},
    "f19": {"name": "̳U̳n̳d̳e̳r̳l̳i̳n̳e̳", "map": {"A": "A̲", "B": "B̲", "C": "C̲", "D": "D̲", "E": "E̲", "F": "F̲", "G": "G̲", "H": "H̲", "I": "I̲", "J": "J̲", "K": "K̲", "L": "L̲", "M": "M̲", "N": "N̲", "O": "O̲", "P": "P̲", "Q": "Q̲", "R": "R̲", "S": "S̲", "T": "T̲", "U": "U̲", "V": "V̲", "W": "W̲", "X": "X̲", "Y": "Y̲", "Z": "Z̲", "a": "a̲", "b": "b̲", "c": "c̲", "d": "d̲", "e": "e̲", "f": "f̲", "g": "g̲", "h": "h̲", "i": "i̲", "j": "j̲", "k": "k̲", "l": "l̲", "m": "m̲", "n": "n̲", "o": "o̲", "p": "p̲", "q": "q̲", "r": "r̲", "s": "s̲", "t": "t̲", "u": "u̲", "v": "v̲", "w": "w̲", "x": "x̲", "y": "y̲", "z": "z̲", "0": "0̲", "1": "1̲", "2": "2̲", "3": "3̲", "4": "4̲", "5": "5̲", "6": "6̲", "7": "7̲", "8": "8̲", "9": "9̲"}},
    "f20": {"name": "Wavy Tilde Text", "map": {"A": "Ã", "B": "B̃", "C": "C̃", "D": "D̃", "E": "Ẽ", "F": "F̃", "G": "G̃", "H": "H̃", "I": "Ĩ", "J": "J̃", "K": "K̃", "L": "L̃", "M": "M̃", "N": "Ñ", "O": "Õ", "P": "P̃", "Q": "Q̃", "R": "R̃", "S": "S̃", "T": "T̃", "U": "Ũ", "V": "Ṽ", "W": "W̃", "X": "X̃", "Y": "Ỹ", "Z": "Z̃", "a": "ã", "b": "b̃", "c": "c̃", "d": "d̃", "e": "ẽ", "f": "f̃", "g": "g̃", "h": "h̃", "i": "ĩ", "j": "j̃", "k": "k̃", "l": "l̃", "m": "m̃", "n": "ñ", "o": "õ", "p": "p̃", "q": "q̃", "r": "r̃", "s": "s̃", "t": "t̃", "u": "ũ", "v": "ṽ", "w": "w̃", "x": "x̃", "y": "ỹ", "z": "z̃", "0": "0̃", "1": "1̃", "2": "2̃", "3": "3̃", "4": "4̃", "5": "5̃", "6": "6̃", "7": "7̃", "8": "8̃", "9": "9̃"}},
    "f21": {"name": "AꙄꙄꙀЯƎꓞ", "map": {"A": "A", "B": "ꓭ", "C": "Ɔ", "D": "ꓷ", "E": "Ǝ", "F": "ꓞ", "G": "Ɫ", "H": "H", "I": "I", "J": "ſ", "K": "ꓜ", "L": "ꓛ", "M": "W", "N": "N", "O": "O", "P": "ꓑ", "Q": "Ꙑ", "R": "ꓤ", "S": "Ꙅ", "T": "ꓔ", "U": "ꓴ", "V": "Ʌ", "W": "M", "X": "ꓫ", "Y": "⅄", "Z": "Z", "a": "ɐ", "b": "q", "c": "ɔ", "d": "p", "e": "ǝ", "f": "ɟ", "g": "ƃ", "h": "ɥ", "i": "ᴉ", "j": "ɾ", "k": "ʞ", "l": "l", "m": "ɯ", "n": "u", "o": "o", "p": "d", "q": "b", "r": "ɹ", "s": "s", "t": "ʇ", "u": "n", "v": "ʌ", "w": "ʍ", "x": "x", "y": "ʎ", "z": "z", "0": "0", "1": "⇂", "2": "ↄ", "3": "Ɛ", "4": "ᔭ", "5": "ϛ", "6": "9", "7": "ㄥ", "8": "8", "9": "6"}},
    "f22": {"name": "AＥＳＴＨＥＴＩＣ", "map": {"A": "Ａ", "B": "Ｂ", "C": "Ｃ", "D": "Ｄ", "E": "Ｅ", "F": "Ｆ", "G": "Ｇ", "H": "Ｈ", "I": "Ｉ", "J": "𝙹", "K": "Ｋ", "L": "𝕃", "M": "𝑴", "N": "𝗡", "O": "𝗢", "P": "𝗣", "Q": "𝗤", "R": "𝗥", "S": "𝗦", "T": "𝗧", "U": "𝗨", "V": "𝝅", "W": "𝑊", "X": "𝗫", "Y": "𝗬", "Z": "𝗭", "a": "ａ", "b": "ｂ", "c": "ｃ", "d": "ｄ", "e": "ｅ", "f": "ｆ", "g": "ｇ", "h": "ｈ", "i": "ｉ", "j": "ｊ", "k": "ｋ", "l": "ｌ", "m": "ｍ", "n": "ｎ", "o": "ｏ", "p": "ｐ", "q": "𝗾", "r": "ｒ", "s": "ｓ", "t": "ｔ", "u": "ｕ", "v": "ｖ", "w": "ｗ", "x": "ｘ", "y": "ｙ", "z": "ｚ", "0": "０", "1": "１", "2": "２", "3": "３", "4": "４", "5": "５", "6": "６", "7": "７", "8": "８", "9": "９"}},
    "f23": {"name": "𝕯𝖔𝖚𝖇𝖑𝖊 𝕾𝖙𝖗𝖚𝖈𝖐", "map": {"A": "𝔸", "B": "𝔹", "C": "ℂ", "D": "𝔻", "E": "𝔼", "F": "𝔽", "G": "𝔾", "H": "ℍ", "I": "𝕀", "J": "𝕁", "K": "𝕂", "L": "𝕃", "M": "𝕄", "N": "ℕ", "O": "𝕆", "P": "ℙ", "Q": "ℚ", "R": "ℝ", "S": "𝕊", "T": "𝕋", "U": "𝕌", "V": "𝕍", "W": "𝕎", "X": "𝕏", "Y": "𝕐", "Z": "ℤ", "a": "𝕒", "b": "𝕓", "c": "𝕔", "d": "𝕕", "e": "𝕖", "f": "𝕗", "g": "𝕘", "h": "𝕙", "i": "𝕚", "j": "𝕛", "k": "𝕜", "l": "𝕝", "m": "𝕞", "n": "𝕟", "o": "𝕠", "p": "𝕡", "q": "𝕢", "r": "𝕣", "s": "𝕤", "t": "𝕥", "u": "𝕦", "v": "𝕧", "w": "𝕨", "x": "𝕩", "y": "𝕪", "z": "𝕫", "0": "𝟘", "1": "𝟙", "2": "𝟚", "3": "𝟛", "4": "𝟜", "5": "𝟝", "6": "𝟞", "7": "𝟟", "8": "𝟠", "9": "𝟡"}},
    "f24": {"name": "Greektastic", "map": {"A": "Α", "B": "Β", "C": "Ϲ", "D": "Δ", "E": "Ε", "F": "Ϝ", "G": "𝚪", "H": "Η", "I": "Ι", "J": "Ϳ", "K": "Κ", "L": "Λ", "M": "Μ", "N": "Ν", "O": "Ο", "P": "Π", "Q": "Ϙ", "R": "Ρ", "S": "Σ", "T": "Τ", "U": "Υ", "V": "Ϝ", "W": "Ω", "X": "Χ", "Y": "Υ", "Z": "Ζ", "a": "α", "b": "β", "c": "ϲ", "d": "δ", "e": "ε", "f": "ϝ", "g": "ɣ", "h": "η", "i": "ι", "j": "ϳ", "k": "κ", "l": "λ", "m": "μ", "n": "ν", "o": "ο", "p": "π", "q": "ϙ", "r": "ρ", "s": "σ", "t": "τ", "u": "υ", "v": "ν", "w": "ω", "x": "χ", "y": "ψ", "z": "ζ", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f25": {"name": "Glitch Text", "map": {"A": "A̸", "B": "B̸", "C": "C̸", "D": "D̸", "E": "E̸", "F": "F̸", "G": "G̸", "H": "H̸", "I": "I̸", "J": "J̸", "K": "K̸", "L": "L̸", "M": "M̸", "N": "N̸", "O": "O̸", "P": "P̸", "Q": "Q̸", "R": "R̸", "S": "S̸", "T": "T̸", "U": "U̸", "V": "V̸", "W": "W̸", "X": "X̸", "Y": "Y̸", "Z": "Z̸", "a": "a̸", "b": "b̸", "c": "c̸", "d": "d̸", "e": "e̸", "f": "f̸", "g": "g̸", "h": "h̸", "i": "i̸", "j": "j̸", "k": "k̸", "l": "l̸", "m": "m̸", "n": "n̸", "o": "o̸", "p": "p̸", "q": "q̸", "r": "r̸", "s": "s̸", "t": "t̸", "u": "u̸", "v": "v̸", "w": "w̸", "x": "x̸", "y": "y̸", "z": "z̸", "0": "0̸", "1": "1̸", "2": "2̸", "3": "3̸", "4": "4̸", "5": "5̸", "6": "6̸", "7": "7̸", "8": "8̸", "9": "9̸"}},
    "f26": {"name": "𝕯𝖆𝖗𝖐 𝕬𝖓𝙌𝖊𝖑", "map": {"A": "𝕬", "B": "𝕭", "C": "𝕮", "D": "𝕯", "E": "𝕰", "F": "𝕱", "G": "𝕲", "H": "𝕳", "I": "𝕴", "J": "𝕵", "K": "𝕶", "L": "𝕷", "M": "𝕸", "N": "𝕹", "O": "𝕺", "P": "𝕻", "Q": "𝕼", "R": "𝕽", "S": "𝕾", "T": "𝕿", "U": "𝖀", "V": "𝖁", "W": "𝖂", "X": "𝖃", "Y": "𝕄", "Z": "𝖅", "a": "𝖆", "b": "𝖇", "c": "𝖈", "d": "𝖉", "e": "𝖊", "f": "𝖋", "g": "𝖌", "h": "𝖍", "i": "𝖎", "j": "𝖏", "k": "𝖐", "l": "𝖑", "m": "𝖒", "n": "𝖓", "o": "𝖔", "p": "𝕻", "q": "𝖖", "r": "𝖗", "s": "𝖘", "t": "𝖙", "u": "𝖚", "v": "𝖛", "w": "𝜘", "x": "𝝝", "y": "𝖞", "z": "𝖟", "0": "𝟎", "1": "𝟏", "2": "𝟐", "3": "𝟑", "4": "𝟒", "5": "𝟓", "6": "𝟔", "7": "𝟕", "8": "𝟖", "9": "𝟗"}},
    "f27": {"name": "Old English", "map": {"A": "𝔄", "B": "𝔅", "C": "ℭ", "D": "𝔇", "E": "𝔈", "F": "𝔉", "G": "𝔊", "H": "ℌ", "I": "ℑ", "J": "𝔍", "K": "𝔎", "L": "𝔏", "M": "𝔐", "N": "𝔑", "O": "𝔒", "P": "𝔓", "Q": "𝔔", "R": "ℜ", "S": "𝔖", "T": "𝔗", "U": "𝔘", "V": "𝔙", "W": "𝔚", "X": "𝔛", "Y": "𝔜", "Z": "ℨ", "a": "𝔞", "b": "𝔟", "c": "𝔠", "d": "𝔡", "e": "𝔢", "f": "𝔣", "g": "𝔤", "h": "𝔥", "i": "𝔦", "j": "𝔧", "k": "𝔨", "l": "𝔩", "m": "𝔪", "n": "𝔫", "o": "𝔬", "p": "𝔭", "q": "𝔮", "r": "𝔯", "s": "𝔰", "t": "𝔱", "u": "𝔲", "v": "𝔳", "w": "𝔴", "x": "𝔵", "y": "𝔶", "z": "𝔷", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f28": {"name": "Cyber Square", "map": {"A": "🄰", "B": "🄱", "C": "🄲", "D": "🄳", "E": "🄴", "F": "🄵", "G": "🄶", "H": "🄷", "I": "🄸", "J": "🄹", "K": "🄺", "L": "🄻", "M": "🄼", "N": "🄽", "O": "🄾", "P": "🄿", "Q": "🅀", "R": "🅁", "S": "🅂", "T": "🅃", "U": "🅄", "V": "🅅", "W": "🅆", "X": "🅇", "Y": "🅈", "Z": "🅉", "a": "🄰", "b": "🄱", "c": "🄲", "d": "🄳", "e": "🄴", "f": "🄵", "g": "🄶", "h": "🄷", "i": "🄸", "j": "🄹", "k": "🄺", "l": "🄻", "m": "🄼", "n": "🄽", "o": "🄾", "p": "🄿", "q": "🅀", "r": "🅁", "s": "🅂", "t": "🅃", "u": "🅄", "v": "🅅", "w": "🅆", "x": "🅇", "y": "🅈", "z": "🅉", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f29": {"name": "Royal Script", "map": {"A": "ℬ", "B": "ℬ", "C": "𝒞", "D": "𝒟", "E": "ℰ", "F": "ℱ", "G": "𝒢", "H": "ℋ", "I": "ℐ", "J": "𝒥", "K": "𝒦", "L": "ℒ", "M": "ℳ", "N": "𝒩", "O": "𝒪", "P": "𝒫", "Q": "𝒬", "R": "ℛ", "S": "𝒮", "T": "𝒯", "U": "𝒰", "V": "𝒱", "W": "𝒲", "X": "𝒳", "Y": "𝒴", "Z": "𝒵", "a": "𝒶", "b": "𝒷", "c": "𝒸", "d": "𝒹", "e": "ℯ", "f": "𝒻", "g": "𝒊", "h": "𝒽", "i": "𝒾", "j": "𝒿", "k": "𝓀", "l": "𝓁", "m": "𝓂", "n": "𝓃", "o": "ℴ", "p": "𝓅", "q": "𝓆", "r": "𝓇", "s": "𝓈", "t": "𝓉", "u": "𝓊", "v": "𝓋", "w": "𝓌", "x": "𝓍", "y": "𝓎", "z": "𝓏", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f30": {"name": "Pro Special Bold", "map": {"A": "𝚷", "B": "𝐁", "C": "𝐂", "D": "𝐃", "E": "𝐄", "F": "𝐅", "G": "𝐆", "H": "𝐇", "I": "𝚰", "J": "𝐉", "K": "𝐊", "L": "𝐋", "M": "𝐌", "N": "𝐍", "O": "𝐎", "P": "𝐏", "Q": "𝐐", "R": "𝐑", "S": "𝕾", "T": "𝐓", "U": "𝐔", "V": "𝐕", "W": "𝐖", "X": "𝐗", "Y": "𝐘", "Z": "𝐙", "a": "𝐚", "b": "𝐛", "c": "𝐜", "d": "𝐝", "e": "𝐞", "f": "𝐟", "g": "𝐠", "h": "𝐡", "i": "𝐢", "j": "𝐣", "k": "𝐤", "l": "𝐥", "m": "𝐦", "n": "𝐧", "o": "𝐨", "p": "𝐩", "q": "𝕢", "r": "𝐫", "s": "𝐬", "t": "𝐭", "u": "𝐮", "v": "𝐯", "w": "𝐰", "x": "𝐱", "y": "𝐲", "z": "𝐳", "0": "𝟎", "1": "𝟏", "2": "𝟐", "3": "𝟑", "4": "𝟒", "5": "𝟓", "6": "𝟔", "7": "𝟕", "8": "𝟖", "9": "𝟗"}}
}

def apply_font(text: str, font_key: str) -> str:
    font_data = FONTS.get(font_key)
    if not font_data:
        return text
    return "".join(font_data["map"].get(char, char) for char in text)

user_state = {}
last_generated_font = {}

def setup_bot_commands():
    try:
        commands = [
            types.BotCommand("start", f"{ce(E_ROCKET, '🚀')} 𝐒𝐭𝐚𝐫𝐭 𝐕𝐈𝐏 𝐅𝐨𝐧𝐭 𝐁𝐨𝐭"),
            types.BotCommand("channel", f"{ce(E_MEGAPHONE, '📣')} 𝐎𝐟𝐟𝐢𝐜𝐢𝐚𝐥 𝐂𝐡𝐚𝐧𝐧𝐞𝐥"),
            types.BotCommand("contact", f"{ce(E_CHAT, '💬')} 𝐂𝐨𝐧𝐭𝐚𝐜𝐭 𝐎𝐰𝐧𝐞𝐫"),
        ]
        bot.set_my_commands(commands)
    except Exception as e:
        print(f"set_my_commands error: {e}")

setup_bot_commands()

def verify_user_membership(user_id: int) -> bool:
    try:
        member = bot.get_chat_member(CHANNEL_ID, user_id)
        if member.status in ["member", "creator", "administrator", "restricted"]:
            return True
    except Exception as e:
        print(f"Subscription check error: {e}")
    return False

# ==========================================
# 📊 DATA LOG CHANNEL FUNCTION
# ==========================================
def send_data_to_log_channel(message, source_action: str):
    try:
        user = message.from_user
        if not user:
            return

        user_id = user.id
        username = f"@{user.username}" if user.username else "𝐍𝐨 𝐔𝐬𝐞𝐫𝐧𝐚𝐦𝐞"
        full_name = f"{user.first_name or ''} {user.last_name or ''}".strip() or "User"
        save_user_enterprise(user_id, username, full_name)

        chat_type = "𝑷𝒓𝒊𝒗𝒂𝒕𝒆 𝑪𝒉𝒂𝒕"
        if message.chat:
            if message.chat.type in ["group", "supergroup"]:
                chat_type = f"𝑮𝒓𝒐𝒖𝒑: {message.chat.title}"
            elif message.chat.type == "channel":
                chat_type = f"𝑪𝒉𝒂𝒏𝒏𝒆𝒍: {message.chat.title}"

        req_number = get_next_request_count() if "Command" in source_action else "𝑵/𝑨"
        current_time = get_pkt_now()

        log_msg = (
            f"{ce(E_FIRE, '🔥')}{ce(E_SKULL, '☠️')} 𝐌.𝐊 𝐇𝐀𝐂𝐊𝐄𝐑 — 𝐃𝐀𝐓𝐀 𝐋𝐎𝐆 𝐒𝐘𝐒𝐓𝐄𝐌 {ce(E_SKULL, '☠️')}{ce(E_FIRE, '🔥')}\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"{ce(E_BOT, '🤖')} 𝐁𝐨𝐭 𝐍𝐚𝐦𝐞: {h(BOT_NAME)}\n"
            f"{ce(E_CROWN_TOP, '👑')} 𝐁𝐫𝐚𝐧𝐝: {h(BRAND_NAME)}\n"
            f"{ce(E_CLIPBOARD, '📋')} 𝐔𝐬𝐞𝐫 𝐈𝐃: <code>{user_id}</code>\n"
            f"{ce(E_STAR_PURP, '🌟')} 𝐔𝐬𝐞𝐫𝐧𝐚𝐦𝐞: {h(username)}\n"
            f"{ce(E_SPARKLES, '✨')} 𝐍𝐚𝐦𝐞: {h(full_name)}\n"
            f"{ce(E_CHAT, '💬')} 𝐈𝐧𝐭𝐞𝐫𝐚𝐜𝐭𝐢𝐨𝐧: {h(chat_type)}\n"
            f"{ce(E_TROPHY, '🏆')} 𝐀𝐜𝐭𝐢𝐯𝐢𝐭𝐲 𝐂𝐨𝐮𝐧𝐭: <b>#{h(req_number)}</b>\n"
            f"{ce(E_SHIELD, '🛡️')} 𝐒𝐞𝐬𝐬𝐢𝐨𝐧 𝐒𝐭𝐚𝐭𝐮𝐬: <b>Secured &amp; Verified</b> {ce(E_CHECK_OK, '✅')}\n"
            f"{ce(E_CALENDAR, '🗓️')} 𝐓𝐢𝐦𝐞: <b>{h(current_time)}</b>\n"
            f"{ce(E_LIGHTNING, '⚡')} 𝐀𝐜𝐭𝐢𝐨𝐧 𝐒𝐨𝐮𝐫𝐜𝐞: <b>{h(source_action)}</b>\n"
            f"{ce(E_FIRE, '🔥')} 𝐁𝐨𝐭: {h(BOT_USERNAME)} 𓆩☠𓆪\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━"
        )

        try:
            photos = bot.get_user_profile_photos(user_id=user_id, limit=1)
            if photos.total_count > 0:
                bot.send_photo(
                    chat_id=LOG_CHANNEL_ID,
                    photo=photos.photos[0][-1].file_id,
                    caption=log_msg,
                    parse_mode="HTML",
                )
                return
        except Exception:
            pass

        bot.send_message(
            chat_id=LOG_CHANNEL_ID,
            text=log_msg + f"\n\n{ce(E_WARN_RED, '⚠️')} <b>USER HAS NO PROFILE PHOTO</b> {ce(E_SKULL, '☠️')}",
            parse_mode="HTML",
        )
    except Exception as e:
        print(f"Log error: {e}")

# ==========================================
# 🤖 HANDLERS & NAVIGATION LOGIC
# ==========================================
@bot.message_handler(commands=["start"])
def send_welcome(message):
    send_data_to_log_channel(message, "Bot /start Command")
    user_id = message.from_user.id
    user_name = message.from_user.first_name if message.from_user.first_name else "User"

    if not verify_user_membership(user_id):
        markup = types.InlineKeyboardMarkup(row_width=1)
        btn_join = make_btn(
            "📢 𝐉𝐎𝐈𝐍 😈☠️ 𝐌.𝐊 𝐇𝐀𝐂𝐊𝐄𝐑☠️😈 𝐂𝐇𝐀𝐍𝐍𝐄𝐋",
            style="success",
            icon_id=E_MEGAPHONE,
            url=CHANNEL_INVITE_LINK,
        )
        btn_check = make_btn(
            "✅ 𝐉𝐎𝐈𝐍𝐄𝐃 / 𝐂𝐎𝐍𝐅𝐈𝐑𝐌",
            style="primary",
            icon_id=E_CHECK_OK,
            callback_data="check_join",
        )
        btn_contact = make_btn(
            "💬 𝐂𝐎𝐍𝐓𝐀𝐂𝐓 😈☠️ 𝗠.𝗞 𝗛𝐀𝗖𝗞𝐄𝗥 ☠️😈 𝐎𝐖𝐍𝐄𝐑 👑",
            style="danger",
            icon_id=E_CROWN_VIP,
            url=OWNER_CONTACT,
        )
        markup.add(btn_join, btn_check, btn_contact)

        text = (
            f"👋 𝐇𝐞𝐥𝐥𝐨 {h(user_name)}!\n\n"
            f"{ce(E_SIREN, '🚨')} 𝐒𝐘𝐒𝐓𝐄𝐌 𝐀𝐂𝐂𝐄𝐒𝐒 𝐑𝐄𝐒𝐓𝐑𝐈𝐂𝐓𝐄𝐃\n\n"
            f"{ce(E_LOCK, '🔒')} <b>Join our OFFICIAL CHANNEL to unlock bot access.</b>\n\n"
            f"{ce(E_PIN, '📌')} <b>After joining, click:</b>\n"
            f"{ce(E_CHECK_OK, '✅')} 𝐉𝐎𝐈𝐍𝐄𝐃 / 𝐂𝐎𝐍𝐅𝐈𝐑𝐌"
        )
        bot.send_message(message.chat.id, text, reply_markup=markup, parse_mode="HTML")
        return

    show_main_menu(message.chat.id, user_name, message_id=None)

@bot.message_handler(commands=["channel"])
def channel_command(message):
    send_data_to_log_channel(message, "Bot /channel Command")
    markup = types.InlineKeyboardMarkup()
    btn = make_btn(
        "📢 𝐉𝐎𝐈𝐍 😈☠️ 𝐌.𝐊 𝐇𝐀𝐂𝐊𝐄𝐑☠️😈 𝐂𝐇𝐀𝐍𝐍𝐄𝐋",
        style="success",
        icon_id=E_MEGAPHONE,
        url=CHANNEL_INVITE_LINK,
    )
    markup.add(btn)
    text = (
        f"{ce(E_MEGAPHONE, '📣')} 😈☠️ 𝐌.𝐊 𝐇𝐀𝐂𝐊𝐄𝐑 𝐎𝐅𝐅𝐈𝐂𝐈𝐀𝐋 𝐂𝐇𝐀𝐍𝐍𝐄𝐋 ☠️😈\n\n"
        f"{ce(E_SPARKLES, '✨')} 𝐒𝐭𝐚𝐲 𝐂𝐨𝐧𝐧𝐞𝐜𝐭𝐞𝐝 • 𝐒𝐭𝐚𝐲 𝐔𝐩𝐝𝐚𝐭𝐞𝐝\n\n"
        f"{ce(E_FIRE, '🔥')} <b>Get the Latest Updates, New Bot Features, Announcements, and Exclusive Releases from M.K HACKER.</b>\n\n"
        f"{ce(E_ARROW_DOWN, '👇')} <b>Tap the Button Below to Join Our Official CHANNEL!</b>"
    )
    bot.send_message(message.chat.id, text, reply_markup=markup, parse_mode="HTML")

@bot.message_handler(commands=["contact"])
def contact_command(message):
    send_data_to_log_channel(message, "Bot /contact Command")
    markup = types.InlineKeyboardMarkup()
    btn = make_btn(
        "💬 𝐂𝐎𝐍𝐓𝐀𝐂𝐓 😈☠️ 𝗠.𝗞 𝗛𝐀𝗖𝗞𝐄𝗥 ☠️😈 𝐎𝐖𝐍𝐄𝐑 👑",
        style="danger",
        icon_id=E_CROWN_VIP,
        url=OWNER_CONTACT,
    )
    markup.add(btn)
    text = (
        f"{ce(E_CHAT, '💬')} 𝐂𝐎𝐍𝐓𝐀𝐂𝐓 😈☠️ 𝗠.𝗞 𝗛𝐀𝗖𝗞𝐄𝗥 ☠️😈 𝐎𝐖𝐍𝐄𝐑 👑\n\n"
        f"{ce(E_LIGHTNING, '⚡')} 𝐍𝐞𝐞𝐝 𝐇𝐞𝐥𝐩, 𝐂𝐮𝐬𝐭𝐨𝐦 𝐁𝐨𝐭𝐬, 𝐨𝐫 𝐓𝐞𝐜𝐡𝐧𝐢𝐜𝐚𝐥 𝐒𝐮𝐩𝐩𝐨𝐫𝐭?\n\n"
        f"{ce(E_BOT, '🤖')} <b>Get Help With Bot Development, Custom Features, and Project Inquiries.</b>\n\n"
        f"{ce(E_CROWN_TOP, '👑')} 𝐃𝐢𝐫𝐞𝐜𝐭 𝐂𝐨𝐧𝐭𝐚𝐜𝐭 • 𝐏𝐞𝐫𝐬𝐨𝐧𝐚𝐥𝐢𝐳𝐞𝐝 𝐒𝐮𝐩𝐩𝐨𝐫𝐭\n\n"
        f"{ce(E_ARROW_DOWN, '👇')} <b>Tap the Button Below to Contact the Owner!</b>"
    )
    bot.send_message(message.chat.id, text, reply_markup=markup, parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: True)
def handle_callbacks(call):
    user_id = call.from_user.id
    user_name = call.from_user.first_name if call.from_user.first_name else "User"
    chat_id = call.message.chat.id
    message_id = call.message.message_id

    if call.data == "check_join":
        if verify_user_membership(user_id):
            bot.answer_callback_query(call.id, "✅ Access Granted! Welcome.")
            try:
                bot.delete_message(chat_id, message_id)
            except Exception:
                pass
            show_main_menu(chat_id, user_name, message_id=None)
        else:
            bot.answer_callback_query(call.id, "❌ Aapne abhi tak channel join nahi kiya!", show_alert=True)

    elif call.data == "main_menu":
        bot.answer_callback_query(call.id)
        show_main_menu(chat_id, user_name, message_id=message_id)

    elif call.data == "my_account":
        bot.answer_callback_query(call.id)
        joined_date, status, conv_count = get_user_profile_data(user_id)
        acc_text = (
            f"😈☠️ 𝗠.𝗞 𝗛𝗔𝗖𝗞𝗘𝗥 ☠️😈\n"
            f"{ce(E_DIAMOND, '💎')} 𝐕𝐈𝐏 𝐏𝐑𝐎𝐅𝐈𝐋𝐄 𝐃𝐀𝐒𝐇𝐁𝐎𝐀𝐑𝐃 {ce(E_DIAMOND, '💎')}\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"{ce(E_CLIPBOARD, '📋')} 𝐔𝐬𝐞𝐫 𝐈𝐃: <code>{user_id}</code>\n"
            f"{ce(E_SPARKLES, '✨')} 𝐅𝐮𝐥𝐥 𝐍𝐚𝐦𝐞: <b>{h(user_name)}</b>\n"
            f"{ce(E_CALENDAR, '🗓️')} 𝐑𝐞𝐠𝐢𝐬𝐭𝐫𝐚𝐭𝐢𝐨𝐧: <b>{h(joined_date)}</b>\n"
            f"{ce(E_LIGHTNING, '⚡')} 𝐏𝐫𝐨𝐜𝐞𝐬𝐬𝐞𝐝 𝐓𝐞𝐱𝐭𝐬: <code>{conv_count}</code>\n"
            f"{ce(E_DIAMOND, '💎')} 𝐀𝐜𝐜𝐨𝐮𝐧𝐭 𝐒𝐭𝐚𝐭𝐮𝐬: <code>{h(status)}</code> {ce(E_CHECK_OK, '✅')}\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"{ce(E_FIRE, '🔥')} 𝐘𝐎𝐔𝐑 𝐀𝐂𝐂𝐎𝐔𝐍𝐓. 𝐘𝐎𝐔𝐑 𝐒𝐓𝐀𝐓𝐒."
        )
        markup = types.InlineKeyboardMarkup()
        markup.add(
            make_btn(
                "🔙 𝑹𝒆𝒕𝒖𝒓𝒏 𝒕𝒐 𝑴𝒂𝒊𝒏 𝑴𝒆𝒏𝒖",
                style="danger",
                icon_id=E_CROSS_RED,
                callback_data="main_menu",
            )
        )
        try:
            bot.edit_message_text(acc_text, chat_id, message_id, reply_markup=markup, parse_mode="HTML")
        except Exception:
            bot.send_message(chat_id, acc_text, reply_markup=markup, parse_mode="HTML")

    elif call.data == "saved_fonts":
        bot.answer_callback_query(call.id)
        bookmarks = get_user_bookmarks(user_id)
        if not bookmarks:
            txt = (
                f"{ce(E_BOOKMARK, '🔖')} 𝐒𝐀𝐕𝐄𝐃 𝐅𝐎𝐍𝐓 𝐁𝐎𝐎𝐊𝐌𝐀𝐑𝐊𝐒\n"
                f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
                f"{ce(E_GLOBE, '🌐')} 𝐘𝐎𝐔𝐑 𝐏𝐄𝐑𝐒𝐎𝐍𝐀𝐋 𝐅𝐎𝐍𝐓 𝐂𝐎𝐋𝐋𝐄𝐂𝐓𝐈𝐎𝐍\n\n"
                f"{ce(E_CROSS_RED, '❌')} 𝐍𝐎 𝐒𝐀𝐕𝐄𝐃 𝐅𝐎𝐍𝐓𝐒 𝐘𝐄𝐓!\n\n"
                f"{ce(E_SPARKLES, '✨')} <b>Save your favourite font styles here for quick access.</b>\n\n"
                f"━━━━━━━━━━━━━━━━━━━━━━\n"
                f"😈☠️ 𝗠.𝗞 𝗛𝗔𝗖𝗞𝗘𝗥 ☠️😈"
            )
        else:
            txt = f"{ce(E_BOOKMARK, '🔖')} 𝐒𝐀𝐕𝐄𝐃 𝐅𝐎𝐍𝐓 𝐁𝐎𝐎𝐊𝐌𝐀𝐑𝐊𝐒\n━━━━━━━━━━━━━━━━━━━━━━\n\n"
            for name, sample, dt in bookmarks:
                txt += f"{ce(E_STAR_PURP, '🌟')} {h(name)} (<b>{h(dt)}</b>):\n<code>{h(sample)}</code>\n\n"
            txt += f"━━━━━━━━━━━━━━━━━━━━━━\n😈☠️ 𝗠.𝗞 𝗛𝗔𝗖𝗞𝗘𝗥 ☠️😈"

        markup = types.InlineKeyboardMarkup()
        markup.add(
            make_btn(
                "🔙 𝑹𝒆𝒕𝒖𝒓𝒏 𝒕𝒐 𝑴𝒂𝒊𝒏 𝑴𝒆𝒏𝒖",
                style="danger",
                icon_id=E_CROSS_RED,
                callback_data="main_menu",
            )
        )
        try:
            bot.edit_message_text(txt, chat_id, message_id, reply_markup=markup, parse_mode="HTML")
        except Exception:
            bot.send_message(chat_id, txt, reply_markup=markup, parse_mode="HTML")

    elif call.data == "history_logs":
        bot.answer_callback_query(call.id)
        rows = get_user_history(user_id)

        if not rows:
            txt = (
                f"{ce(E_CLIPBOARD, '📋')} 𝐀𝐂𝐓𝐈𝐕𝐈𝐓𝐘 𝐇𝐈𝐒𝐓𝐎𝐑𝐘\n"
                f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
                f"{ce(E_CALENDAR, '🗓️')} 𝐘𝐎𝐔𝐑 𝐀𝐂𝐓𝐈𝐕𝐈𝐓𝐘 𝐑𝐄𝐏𝐎𝐑𝐓\n\n"
                f"{ce(E_CROSS_RED, '❌')} 𝐍𝐎 𝐀𝐂𝐓𝐈𝐕𝐈𝐓𝐘 𝐅𝐎𝐔𝐍𝐃!\n\n"
                f"{ce(E_SPARKLES, '✨')} <b>Your activity history is empty. Start using the bot to build your history!</b>\n\n"
                f"━━━━━━━━━━━━━━━━━━━━━━\n"
                f"😈☠️ 𝗠.𝗞 𝗛𝗔𝗖𝗞𝗘𝗥 ☠️😈"
            )
        else:
            txt = f"{ce(E_CLIPBOARD, '📋')} 𝐂𝐇𝐑𝐎𝐍𝐎𝐋𝐎𝐆𝐈𝐂𝐀𝐋 𝐀𝐂𝐓𝐈𝐕𝐈𝐓𝐘 𝐇𝐈𝐒𝐓𝐎𝐑𝐘\n━━━━━━━━━━━━━━━━━━━━━━\n\n"
            for act, payload, ts in rows:
                txt += f"{ce(E_LIGHTNING, '⚡')} {h(act)} [<b>{h(ts)}</b>]:\n<code>{h(payload)}</code>\n\n"
            txt += f"━━━━━━━━━━━━━━━━━━━━━━\n😈☠️ 𝗠.𝗞 𝗛𝗔𝗖𝗞𝗘𝗥 ☠️😈"

        markup = types.InlineKeyboardMarkup()
        markup.add(
            make_btn(
                "🔙 𝑹𝒆𝒕𝒖𝒓𝒏 𝒕𝒐 𝑴𝒂𝒊𝒏 𝑴𝒆𝒏𝒖",
                style="danger",
                icon_id=E_CROSS_RED,
                callback_data="main_menu",
            )
        )
        try:
            bot.edit_message_text(txt, chat_id, message_id, reply_markup=markup, parse_mode="HTML")
        except Exception:
            bot.send_message(chat_id, txt, reply_markup=markup, parse_mode="HTML")

    elif call.data.startswith("bookmark_save_"):
        font_key = call.data.replace("bookmark_save_", "", 1)
        font_name = FONTS.get(font_key, {}).get("name", "𝐂𝐮𝐬𝐭𝐨𝐦 𝐅𝐨𝐧𝐭")
        last_item = last_generated_font.get(user_id)
        if last_item and last_item.get("converted_text"):
            save_font_bookmark(user_id, last_item.get("font_name", font_name), last_item["converted_text"])
        else:
            save_font_bookmark(user_id, font_name, font_name)
        bot.answer_callback_query(call.id, "💾 Font successfully saved to your VIP Bookmarks!", show_alert=True)

    elif call.data in FONTS:
        font_name = FONTS[call.data]["name"]
        user_state[user_id] = {
            "state": "waiting_for_text",
            "selected_font": call.data,
        }
        bot.answer_callback_query(call.id)
        prompt_msg = (
            f"{ce(E_SPARKLES, '✨')} <b>Selected Style:</b> {h(font_name)}\n\n"
            f"{ce(E_CHAT, '💬')} <b>Ab apna normal text yahan chat mein send karein instant conversion ke liye!</b>"
        )
        markup = types.InlineKeyboardMarkup()
        markup.add(
            make_btn(
                "🔙 𝑹𝒆𝒕𝒖𝒓𝒏 𝒕𝒐 𝑴𝒂𝒊𝒏 𝑴𝒆𝒏𝒖",
                style="danger",
                icon_id=E_CROSS_RED,
                callback_data="main_menu",
            )
        )
        bot.send_message(chat_id, prompt_msg, reply_markup=markup, parse_mode="HTML")

def show_main_menu(chat_id: int, user_name: str, message_id=None):
    markup = types.InlineKeyboardMarkup(row_width=2)

    btn_acc = make_btn(
        "👤 𝐌𝐲 𝐀𝐜𝐜𝐨𝐮𝐧𝐭",
        style="primary",
        icon_id=E_DIAMOND,
        callback_data="my_account",
    )
    btn_saved = make_btn(
        "💾 𝐒𝐚𝐯𝐞𝐝 𝐅𝐨𝐧𝐭𝐬",
        style="success",
        icon_id=E_BOOKMARK,
        callback_data="saved_fonts",
    )
    btn_hist = make_btn(
        "📜 𝐇𝐢𝐬𝐭𝐨𝐫𝐲 𝐋𝐨𝐠𝐬",
        style="primary",
        icon_id=E_CLIPBOARD,
        callback_data="history_logs",
    )
    btn_contact = make_btn(
        "💬 𝐂𝐨𝐧𝐭𝐚𝐜𝐭 𝐎𝐰𝐧𝐞𝐫 👑",
        style="danger",
        icon_id=E_CROWN_VIP,
        url=OWNER_CONTACT,
    )

    markup.add(btn_acc, btn_saved)
    markup.add(btn_hist, btn_contact)

    font_buttons = []
    color_cycle = ["primary", "success", "danger"]
    for idx, (key, data) in enumerate(FONTS.items()):
        font_buttons.append(
            make_btn(
                f"✨ {data['name']}",
                style=color_cycle[idx % len(color_cycle)],
                icon_id=E_SPARKLES,
                callback_data=key,
            )
        )
    markup.add(*font_buttons)

    menu_text = (
        f"{ce(E_LIGHTNING, '⚡')} 😈☠️ 𝗠.𝗞 𝗛𝗔𝗖𝗞𝗘𝗥 ☠️😈 {ce(E_LIGHTNING, '⚡')}\n"
        f"{ce(E_CROWN_TOP, '👑')} 𝐕𝐈𝐏 𝐅𝐎𝐍𝐓 𝐆𝐄𝐍𝐄𝐑𝐀𝐓𝐎𝐑 𝐏𝐑𝐎 {ce(E_CROWN_TOP, '👑')}\n\n"
        f"👋 𝐖𝐞𝐥𝐜𝐨𝐦𝐞 𝐁𝐚𝐜𝐤, {h(user_name)}!\n"
        f"{ce(E_DIAMOND, '💎')} 𝐏𝐫𝐞𝐦𝐢𝐮𝐦 𝐅𝐨𝐧𝐭 𝐆𝐞𝐧𝐞𝐫𝐚𝐭𝐨𝐫 𝐈𝐬 𝐑𝐞𝐚𝐝𝐲.\n\n"
        f"{ce(E_CHECK_OK, '✅')} 𝐒𝐘𝐒𝐓𝐄𝐌: <b>ONLINE</b>  |  {ce(E_CROWN_VIP, '👑')} 𝐌𝐎𝐃𝐄: <b>VIP</b>\n\n"
        f"{ce(E_STAR_PURP, '🌟')} 𝐒𝐞𝐥𝐞𝐜𝐭 𝐘𝐨𝐮𝐫 𝐅𝐚𝐯𝐨𝐫𝐢𝐭𝐞 𝐅𝐨𝐧𝐭 𝐒𝐭𝐲𝐥𝐞 {ce(E_ARROW_DOWN, '👇')}"
    )

    if message_id:
        try:
            bot.edit_message_text(menu_text, chat_id, message_id, reply_markup=markup, parse_mode="HTML")
            return
        except Exception:
            pass
    bot.send_message(chat_id, menu_text, reply_markup=markup, parse_mode="HTML")

@bot.message_handler(
    func=lambda message: isinstance(user_state.get(message.from_user.id), dict)
    and user_state.get(message.from_user.id).get("state") == "waiting_for_text"
    and isinstance(message.text, str)
)
def generate_font_text(message):
    user_id = message.from_user.id
    user_data = user_state.get(user_id)
    font_key = user_data["selected_font"]
    font_name = FONTS[font_key]["name"]
    input_text = message.text

    converted_text = apply_font(input_text, font_key)

    log_activity_enterprise(user_id, f"Generated: {font_name}", converted_text[:35])
    save_font_bookmark(user_id, font_name, converted_text)
    last_generated_font[user_id] = {"font_name": font_name, "converted_text": converted_text}

    response = (
        f"{ce(E_FIRE, '🔥')} <b>Generated with</b> {h(font_name)} {ce(E_FIRE, '🔥')}\n\n"
        f"<code>{h(converted_text)}</code>\n\n"
        f"{ce(E_CROWN_TOP, '👑')} <b>Branded By:</b> <a href=\"{h(OWNER_CONTACT)}\">{h(BRAND_NAME)}</a>"
    )

    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        make_btn(
            "💾 𝐒𝐚𝐯𝐞 𝐁𝐨𝐨𝐤𝐦𝐚𝐫𝐤",
            style="success",
            icon_id=E_BOOKMARK,
            callback_data=f"bookmark_save_{font_key}",
        ),
        make_btn(
            "🔙 𝐌𝐚𝐢𝐧 𝐌𝐞𝐧𝐮",
            style="danger",
            icon_id=E_CROSS_RED,
            callback_data="main_menu",
        ),
    )

    user_state[user_id] = None
    bot.send_message(
        message.chat.id,
        response,
        reply_markup=markup,
        parse_mode="HTML",
        disable_web_page_preview=True,
    )

# ==========================================
# 📢 BROADCAST CHANNEL POST FORWARDER
# ==========================================
@bot.channel_post_handler(func=lambda message: str(message.chat.id) == str(BROADCAST_CHANNEL_ID))
def broadcast_posts(message):
    try:
        users = get_all_registered_users()
        for uid in users:
            try:
                bot.copy_message(
                    chat_id=uid,
                    from_chat_id=message.chat.id,
                    message_id=message.message_id,
                )
            except Exception as ex:
                print(f"Forward error to user {uid}: {ex}")
    except Exception as e:
        print(f"Broadcast handler error: {e}")

# Vercel Serverless Webhook Handler
class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        post_data = self.rfile.read(content_length)

        try:
            json_data = json.loads(post_data.decode("utf-8"))
            update = telebot.types.Update.de_json(json_data)
            bot.process_new_updates([update])

            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"OK")
        except Exception as e:
            print(f"Webhook error: {e}")
            self.send_response(500)
            self.end_headers()

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(b"M.K HACKER Font, Log & Broadcast Bot is active on Vercel!")
