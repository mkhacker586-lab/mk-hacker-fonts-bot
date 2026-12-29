import os
import re
import json
import datetime
import urllib.request
from http.server import BaseHTTPRequestHandler
import telebot
from telebot import types

# ==========================================
# 🚀 M.K HACKER OFFICIAL CONFIG & SYSTEM CORE
# ==========================================
TOKEN = os.environ.get(
    "BOT_TOKEN",
    os.environ.get("TELEGRAM_BOT_TOKEN", "8891413386:AAEmVXJ2CIHZUJtmL-jEWR5VDa8VgIho_CQ"),
).strip()
bot = telebot.TeleBot(TOKEN, threaded=False)

UPSTASH_REDIS_REST_URL = os.environ.get("UPSTASH_REDIS_REST_URL", "").strip().rstrip("/")
UPSTASH_REDIS_REST_TOKEN = os.environ.get("UPSTASH_REDIS_REST_TOKEN", "").strip().strip('"').strip("'")

ADMIN_USER_ID = int(os.environ.get("ADMIN_USER_ID", "8791893329"))
WEBHOOK_URL = os.environ.get("WEBHOOK_URL", "https://mk-hacker-fonts-bot.vercel.app/api/bot").strip()
BOT_KEY_PREFIX = os.environ.get("BOT_KEY_PREFIX", "mk_official_bot").strip()
SHARED_KEY_PREFIX = os.environ.get("SHARED_KEY_PREFIX", "mk_shared_all_bots").strip()

CHANNEL_ID = os.environ.get("VERIFY_CHANNEL_ID", "-1004404606781").strip()
LOG_CHANNEL_ID = int(os.environ.get("LOG_CHANNEL_ID", "-1004320753506"))

BROADCAST_CHANNEL_PLAIN_ID = int(os.environ.get("BROADCAST_CHANNEL_PLAIN_ID", "-1004322168174"))
BROADCAST_CHANNEL_FIXED_ID = int(os.environ.get("BROADCAST_CHANNEL_FIXED_ID", "-1005852785909"))
BROADCAST_CHANNEL_ASK_ID = int(os.environ.get("BROADCAST_CHANNEL_ASK_ID", "-1005658871985"))

CHANNEL_INVITE_LINK = os.environ.get("CHANNEL_LINK", "https://t.me/MK_HACKERR586").strip()
OWNER_CONTACT = os.environ.get("OWNER_LINK", "https://t.me/MK_HACKER586").strip()
BRAND_URL = os.environ.get("BRAND_URL", "https://t.me/MK_HACKER586").strip()
BRAND_NAME = os.environ.get("BRAND_NAME", "😈☠️ 𝗠.𝗞 𝗛𝗔𝗖𝗞𝗘𝗥 ☠️😈").strip()
BOT_NAME = os.environ.get("BOT_NAME", "😈😘么𝐌.𝐊 𝐇𝐀𝐂𝐊𝐄𝐑 𝐅𝐎𝐍𝐓'𝐒 𝐁𝐎𝐓么😘😈").strip()
BOT_USERNAME = os.environ.get("BOT_USERNAME", "@MK_HACKER_FONTS_BOT").strip()
BOT_START_URL = os.environ.get("BOT_START_URL", f"https://t.me/{BOT_USERNAME.lstrip('@')}?start=start").strip()

CUSTOM_EMOJI_MODE = "live_custom_only_bot_and_log_with_fallback"

# ==========================================
# 🪄 CODEX PREMIUM EMOJI IDs (SYNCED)
# ==========================================
E_ROCKET = "5188481279963715781"
E_CROWN_VIP = "6217457162348663884"
E_CROWN_TOP = "5217822164362739968"
E_FIRE = "5990073381720953601"
E_SKULL = "5990073381720953601"
E_DEVIL = "5370856741086960948"
E_KISS = "5373189724372474575"
E_GAMING = "5467583879948803288"
E_BACK = "5253997076169115797"
E_RAINBOW = "5989971676895383397"
E_SPARKLES = "5325547803936572038"
E_STAR_PURP = "5936034468274901264"
E_DIAMOND = "5427168083074628963"
E_CHECK_OK = "5206607081334906820"
E_CROSS_RED = "5210952531676504517"
E_SIREN = "5395695537687123235"
E_LOCK = "5296369303661067030"
E_SHIELD = "5251203410396458957"
E_MEGAPHONE = "5424818078833715060"
E_CHAT = "5443038326535759644"
E_LIGHTNING = "5456140674028019486"
E_BOOKMARK = "5222444124698853913"
E_CLIPBOARD = "5197269100878907942"
E_BOT = "5983534401386976295"
E_TROPHY = "6267149259653518704"
E_WARN_RED = "5420323339723881652"
E_CALENDAR = "5413879192267805083"
E_BELL = "6264510702329797113"
E_PIN = "5397782960512444700"
E_PEOPLE = "5453957997418004470"
E_STATS = "5231200819986047254"
E_CLOCK = "5440621591387980068"
E_HEART = "5337080053119336309"
E_PLANE = "6276295766172502413"

# Custom Emoji Digits (0-9) + Arrow (➤) for 70-font counters
E_ARROW = "5298831909059573013"
DIGIT_EMOJI_IDS = {
    "0": ("5253962871049564199", "0"),
    "1": ("5249450556933550940", "1"),
    "2": ("5251425391486183744", "2"),
    "3": ("5249051365493190415", "3"),
    "4": ("5249195616264795562", "4"),
    "5": ("5255905553477021167", "5"),
    "6": ("5255784757521821225", "6"),
    "7": ("5256094781146149805", "7"),
    "8": ("5253491966540263514", "8"),
    "9": ("5255932912418697495", "9"),
}

SERIF_MAP = {
    "A": "𝐀", "B": "𝐁", "C": "𝐂", "D": "𝐃", "E": "𝐄", "F": "𝐅", "G": "𝐆", "H": "𝐇", "I": "𝐈",
    "J": "𝐉", "K": "𝐊", "L": "𝐋", "M": "𝐌", "N": "𝐍", "O": "𝐎", "P": "𝐏", "Q": "𝐐", "R": "𝐑",
    "S": "𝐒", "T": "𝐓", "U": "𝐔", "V": "𝐕", "W": "𝐖", "X": "𝐗", "Y": "𝐘", "Z": "𝐙",
    "a": "𝐚", "b": "𝐛", "c": "𝐜", "d": "𝐝", "e": "𝐞", "f": "𝐟", "g": "𝐠", "h": "𝐡", "i": "𝐢",
    "j": "𝐣", "k": "𝐤", "l": "𝐥", "m": "𝐦", "n": "𝐧", "o": "𝐨", "p": "𝐩", "q": "𝐪", "r": "𝐫",
    "s": "𝐬", "t": "𝐭", "u": "𝐮", "v": "𝐯", "w": "𝐰", "x": "𝐱", "y": "𝐲", "z": "𝐳",
    "0": "𝟎", "1": "𝟏", "2": "𝟐", "3": "𝟑", "4": "𝟒", "5": "𝟓", "6": "𝟔", "7": "𝟕", "8": "𝟖", "9": "𝟗",
}


def to_serif(text: str) -> str:
    return "".join(SERIF_MAP.get(ch, ch) for ch in str(text))


def h(text: str) -> str:
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


# ==========================================
# ✨ LIVE CUSTOM EMOJI ENGINE
# ==========================================
def ce(emoji_id: str, fallback: str = "") -> str:
    fb = fallback if fallback else "✨"
    return f'<tg-emoji emoji-id="{emoji_id}">{fb}</tg-emoji>'


def strip_tg_emoji_to_fallback(html_text: str) -> str:
    return re.sub(r"<tg-emoji[^>]*>(.*?)</tg-emoji>", r"\1", html_text, flags=re.DOTALL)


def _strip_btn_icons(markup):
    if not markup or not hasattr(markup, "keyboard"):
        return markup
    for row in markup.keyboard:
        for btn in row:
            try:
                if hasattr(btn, "icon_custom_emoji_id"):
                    delattr(btn, "icon_custom_emoji_id")
            except Exception:
                pass
            orig_to_dict = btn.to_dict

            def _clean_dict(_self=btn, _orig=orig_to_dict):
                d = _orig()
                d.pop("icon_custom_emoji_id", None)
                d.pop("style", None)
                return d

            btn.to_dict = _clean_dict
    return markup


def brand_text_html() -> str:
    return f'<a href="{h(BRAND_URL)}"><b>{h(BRAND_NAME)}</b></a>'


def bot_title_html() -> str:
    return f"<b>{h(BOT_NAME)}</b>"


def contact_owner_label() -> str:
    return f'{ce(E_CROWN_TOP, "👑")} 𝐂𝐎𝐍𝐓𝐀𝐂𝐓 𝐎𝐖𝐍𝐄𝐑 {ce(E_CHAT, "💬")}'


def contact_owner_btn_text() -> str:
    return "𝐂𝐎𝐍𝐓𝐀𝐂𝐓 𝐎𝐖𝐍𝐄𝐑"


def return_menu_btn_text() -> str:
    return "𝐑𝐞𝐭𝐮𝐫𝐧 𝐭𝐨 𝐌𝐚𝐢𝐧 𝐌𝐞𝐧𝐮"


def stylish_fonts_btn_text() -> str:
    return "𝐒𝐭𝐲𝐥𝐢𝐬𝐡 𝐀𝐮𝐭𝐨 𝐅𝐨𝐧𝐭𝐬"


def make_btn(
    text: str,
    style: str = "primary",
    icon_id: str | None = None,
    callback_data: str | None = None,
    url: str | None = None,
) -> types.InlineKeyboardButton:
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


def send_html(chat_id: int, text: str, reply_markup=None):
    return bot.send_message(
        chat_id,
        text,
        reply_markup=reply_markup,
        parse_mode="HTML",
        disable_web_page_preview=True,
    )


def edit_html(chat_id: int, message_id: int, text: str, reply_markup=None):
    return bot.edit_message_text(
        text,
        chat_id,
        message_id,
        reply_markup=reply_markup,
        parse_mode="HTML",
        disable_web_page_preview=True,
    )


def send_photo_safe(chat_id: int, photo_file_id: str, caption: str, reply_markup=None, normal_only: bool = False):
    if normal_only:
        return bot.send_photo(
            chat_id=chat_id,
            photo=photo_file_id,
            caption=strip_tg_emoji_to_fallback(caption),
            reply_markup=_strip_btn_icons(reply_markup),
            parse_mode="HTML",
        )
    return bot.send_photo(
        chat_id=chat_id,
        photo=photo_file_id,
        caption=caption,
        reply_markup=reply_markup,
        parse_mode="HTML",
    )


def return_menu_markup() -> types.InlineKeyboardMarkup:
    kb = types.InlineKeyboardMarkup(row_width=1)
    kb.add(make_btn(return_menu_btn_text(), style="danger", icon_id=E_BACK, callback_data="main_menu"))
    return kb


def post_return_markup() -> types.InlineKeyboardMarkup:
    kb = types.InlineKeyboardMarkup(row_width=2)
    kb.add(
        make_btn("𝐒𝐚𝐯𝐞 𝐅𝐨𝐧𝐭", style="success", icon_id=E_BOOKMARK, callback_data="save_current_font"),
        make_btn("𝐒𝐚𝐯𝐞𝐝 𝐅𝐨𝐧𝐭𝐬", style="primary", icon_id=E_STAR_PURP, callback_data="saved_fonts"),
    )
    kb.add(make_btn(return_menu_btn_text(), style="danger", icon_id=E_BACK, callback_data="main_menu"))
    return kb


def profile_menu_markup() -> types.InlineKeyboardMarkup:
    kb = types.InlineKeyboardMarkup(row_width=2)
    kb.add(
        make_btn("𝐒𝐚𝐯𝐞𝐝 𝐅𝐨𝐧𝐭𝐬", style="success", icon_id=E_BOOKMARK, callback_data="saved_fonts"),
        make_btn("𝐇𝐢𝐬𝐭𝐨𝐫𝐲 𝐋𝐨𝐠𝐬", style="primary", icon_id=E_CLIPBOARD, callback_data="history_logs"),
    )
    kb.add(
        make_btn(contact_owner_btn_text(), style="danger", icon_id=E_CROWN_TOP, url=OWNER_CONTACT),
        make_btn("𝐌.𝐊 𝐎𝐅𝐅𝐈𝐂𝐈𝐀𝐋 𝐂𝐇𝐀𝐍𝐍𝐄𝐋", style="success", icon_id=E_MEGAPHONE, url=CHANNEL_INVITE_LINK),
    )
    kb.add(
        make_btn(return_menu_btn_text(), style="danger", icon_id=E_BACK, callback_data="main_menu"),
    )
    return kb


def get_pkt_now(fmt: str = "%d %b %Y, %I:%M %p") -> str:
    return (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=5)).strftime(fmt)


# ==========================================
# 🗄️ PERMANENT STORAGE (UPSTASH REDIS REST)
# ==========================================
_MEMORY_STORE = {
    "users": {},
    "user_ids": set(),
    "blocked_ids": set(),
    "bookmarks": {},
    "history": {},
    "counters": {},
    "drafts": {},
    "active_draft": "",
    "states": {},
    "last_font": {},
}
LAST_REDIS_ERROR = ""


def redis_enabled() -> bool:
    return bool(
        UPSTASH_REDIS_REST_URL
        and UPSTASH_REDIS_REST_TOKEN
        and (UPSTASH_REDIS_REST_URL.startswith("https://") or UPSTASH_REDIS_REST_URL.startswith("http://"))
    )


def redis_cmd(*args):
    global LAST_REDIS_ERROR
    if not redis_enabled():
        LAST_REDIS_ERROR = "Set UPSTASH_REDIS_REST_URL & UPSTASH_REDIS_REST_TOKEN"
        return None
    try:
        payload = json.dumps(list(args)).encode("utf-8")
        req = urllib.request.Request(
            UPSTASH_REDIS_REST_URL,
            data=payload,
            headers={
                "Authorization": f"Bearer {UPSTASH_REDIS_REST_TOKEN}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=4) as resp:
            parsed = json.loads(resp.read().decode("utf-8"))
            if isinstance(parsed, dict) and parsed.get("error"):
                LAST_REDIS_ERROR = str(parsed["error"])
                return None
            LAST_REDIS_ERROR = ""
            return parsed.get("result") if isinstance(parsed, dict) else parsed
    except Exception as e:
        LAST_REDIS_ERROR = str(e)
        return None


def redis_pipeline(commands: list):
    global LAST_REDIS_ERROR
    if not redis_enabled():
        LAST_REDIS_ERROR = "Set UPSTASH_REDIS_REST_URL & UPSTASH_REDIS_REST_TOKEN"
        return None
    try:
        req = urllib.request.Request(
            f"{UPSTASH_REDIS_REST_URL}/pipeline",
            data=json.dumps(commands).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {UPSTASH_REDIS_REST_TOKEN}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=4) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if isinstance(data, list):
                LAST_REDIS_ERROR = ""
                return [item.get("result") if isinstance(item, dict) else item for item in data]
            return None
    except Exception as e:
        LAST_REDIS_ERROR = str(e)
        return None


def set_user_state(user_id: int, state_dict: dict | None):
    uid = str(user_id)
    if state_dict is None:
        _MEMORY_STORE["states"].pop(uid, None)
        redis_cmd("DEL", f"{BOT_KEY_PREFIX}:state:{uid}")
    else:
        _MEMORY_STORE["states"][uid] = state_dict
        redis_cmd("SETEX", f"{BOT_KEY_PREFIX}:state:{uid}", 900, json.dumps(state_dict))


def get_user_state(user_id: int) -> dict | None:
    uid = str(user_id)
    if uid in _MEMORY_STORE["states"]:
        return _MEMORY_STORE["states"][uid]
    raw = redis_cmd("GET", f"{BOT_KEY_PREFIX}:state:{uid}")
    if raw:
        try:
            d = json.loads(raw) if isinstance(raw, str) else raw
            if isinstance(d, dict):
                _MEMORY_STORE["states"][uid] = d
                return d
        except Exception:
            pass
    return None


def set_last_font(user_id: int, data: dict):
    uid = str(user_id)
    _MEMORY_STORE["last_font"][uid] = data
    redis_cmd("SETEX", f"{BOT_KEY_PREFIX}:last_font:{uid}", 1800, json.dumps(data))


def get_last_font(user_id: int) -> dict | None:
    uid = str(user_id)
    if uid in _MEMORY_STORE["last_font"]:
        return _MEMORY_STORE["last_font"][uid]
    raw = redis_cmd("GET", f"{BOT_KEY_PREFIX}:last_font:{uid}")
    if raw:
        try:
            d = json.loads(raw) if isinstance(raw, str) else raw
            if isinstance(d, dict):
                _MEMORY_STORE["last_font"][uid] = d
                return d
        except Exception:
            pass
    return None


def _read_local_set(path: str) -> set:
    try:
        if os.path.exists(path):
            data = json.loads(open(path, "r").read() or "[]")
            if isinstance(data, list):
                return {int(x) for x in data}
    except Exception:
        pass
    return set()


def _write_local_set(path: str, s: set):
    try:
        with open(path, "w") as f:
            f.write(json.dumps(sorted(int(x) for x in s)))
    except Exception:
        pass


USERS_DB_FILE = f"/tmp/users_db_{SHARED_KEY_PREFIX}.json"
BLOCKED_DB_FILE = f"/tmp/blocked_db_{BOT_KEY_PREFIX}.json"


def increment_activity_counters(event_type: str) -> dict:
    now_pkt = get_pkt_now("%Y-%m-%d")
    month_str = get_pkt_now("%Y-%m")
    if event_type == "join":
        life_key = f"{BOT_KEY_PREFIX}:join_counter"
        month_key = f"{BOT_KEY_PREFIX}:join_monthly:{month_str}"
        day_key = f"{BOT_KEY_PREFIX}:join_daily:{now_pkt}"
    else:
        life_key = f"{BOT_KEY_PREFIX}:start_counter"
        month_key = f"{BOT_KEY_PREFIX}:start_monthly:{month_str}"
        day_key = f"{BOT_KEY_PREFIX}:start_daily:{now_pkt}"

    res = redis_pipeline([["INCR", life_key], ["INCR", month_key], ["INCR", day_key]])
    if isinstance(res, list) and len(res) == 3 and all(x is not None for x in res):
        return {"lifetime": int(res[0]), "monthly": int(res[1]), "daily": int(res[2])}

    for k in (life_key, month_key, day_key):
        _MEMORY_STORE["counters"][k] = int(_MEMORY_STORE["counters"].get(k, 0)) + 1
    return {
        "lifetime": _MEMORY_STORE["counters"][life_key],
        "monthly": _MEMORY_STORE["counters"][month_key],
        "daily": _MEMORY_STORE["counters"][day_key],
    }


def save_user_enterprise(user_id: int, username: str, full_name: str, source_tag: str = "interaction"):
    uid_str = str(user_id)
    now_pkt = get_pkt_now()
    users_set_key = f"{SHARED_KEY_PREFIX}:users_set"
    bot_users_key = f"{BOT_KEY_PREFIX}:users_set"
    blocked_key = f"{BOT_KEY_PREFIX}:blocked_users_set"
    user_key = f"{BOT_KEY_PREFIX}:user:{uid_str}"

    local_users = _read_local_set(USERS_DB_FILE)
    local_users.add(int(user_id))
    _write_local_set(USERS_DB_FILE, local_users)

    cmds = [
        ["SADD", users_set_key, uid_str],
        ["SADD", bot_users_key, uid_str],
        ["SREM", blocked_key, uid_str],
    ]
    if source_tag == "start":
        cmds.append(["SADD", f"{BOT_KEY_PREFIX}:start_users_set", uid_str])
    elif source_tag == "join":
        cmds.append(["SADD", f"{BOT_KEY_PREFIX}:join_users_set", uid_str])
    cmds.append(["HSET", f"{BOT_KEY_PREFIX}:users_meta", uid_str, json.dumps({
        "name": full_name or "User",
        "username": username,
        "source": source_tag,
        "bot": BOT_USERNAME,
        "last_seen": now_pkt,
    })])
    redis_pipeline(cmds)

    _MEMORY_STORE["user_ids"].add(user_id)
    _MEMORY_STORE["blocked_ids"].discard(user_id)
    if uid_str not in _MEMORY_STORE["users"]:
        _MEMORY_STORE["users"][uid_str] = {
            "user_id": user_id, "username": username, "full_name": full_name or "User",
            "joined_date": now_pkt, "vip_status": "ELITE", "conversions_count": 0,
        }


def mark_user_blocked(uid: int):
    uid_int = int(uid)
    _MEMORY_STORE["blocked_ids"].add(uid_int)
    local_b = _read_local_set(BLOCKED_DB_FILE)
    local_b.add(uid_int)
    _write_local_set(BLOCKED_DB_FILE, local_b)
    redis_cmd("SADD", f"{BOT_KEY_PREFIX}:blocked_users_set", str(uid_int))


def get_blocked_users() -> set:
    out = set(_MEMORY_STORE["blocked_ids"]) | _read_local_set(BLOCKED_DB_FILE)
    res = redis_cmd("SMEMBERS", f"{BOT_KEY_PREFIX}:blocked_users_set")
    if isinstance(res, list):
        for x in res:
            try:
                out.add(int(x))
            except Exception:
                pass
    return out


def reset_blocked_users() -> int:
    cnt = len(get_blocked_users())
    _MEMORY_STORE["blocked_ids"].clear()
    _write_local_set(BLOCKED_DB_FILE, set())
    redis_cmd("DEL", f"{BOT_KEY_PREFIX}:blocked_users_set")
    return cnt


def log_activity_enterprise(user_id: int, action: str, payload: str):
    uid_str = str(user_id)
    ts = get_pkt_now()
    entry = {"action_type": action, "payload": payload, "timestamp": ts}
    _MEMORY_STORE["history"].setdefault(uid_str, []).insert(0, entry)
    _MEMORY_STORE["history"][uid_str] = _MEMORY_STORE["history"][uid_str][:50]
    redis_pipeline([
        ["LPUSH", f"{BOT_KEY_PREFIX}:history:{uid_str}", json.dumps(entry)],
        ["LTRIM", f"{BOT_KEY_PREFIX}:history:{uid_str}", 0, 49],
    ])


def get_user_profile_data(user_id: int):
    uid_str = str(user_id)
    mem_u = _MEMORY_STORE["users"].get(uid_str)
    if mem_u:
        return (mem_u.get("joined_date", get_pkt_now()), mem_u.get("vip_status", "ELITE"), len(get_user_history(user_id)))
    return (get_pkt_now(), "ELITE", 0)


def save_font_bookmark(user_id: int, name: str, text: str):
    uid_str = str(user_id)
    dt = get_pkt_now("%d %b %Y")
    item = {"font_name": name, "sample_text": text, "saved_date": dt}
    _MEMORY_STORE["bookmarks"].setdefault(uid_str, []).insert(0, item)
    _MEMORY_STORE["bookmarks"][uid_str] = _MEMORY_STORE["bookmarks"][uid_str][:30]
    redis_pipeline([
        ["LPUSH", f"{BOT_KEY_PREFIX}:bookmarks:{uid_str}", json.dumps(item)],
        ["LTRIM", f"{BOT_KEY_PREFIX}:bookmarks:{uid_str}", 0, 29],
    ])


def get_user_bookmarks(user_id: int):
    uid_str = str(user_id)
    rows_raw = redis_cmd("LRANGE", f"{BOT_KEY_PREFIX}:bookmarks:{uid_str}", 0, 14)
    if isinstance(rows_raw, list) and rows_raw:
        out = []
        for r in rows_raw:
            try:
                d = json.loads(r) if isinstance(r, str) else r
                out.append((d.get("font_name", ""), d.get("sample_text", ""), d.get("saved_date", "")))
            except Exception:
                pass
        if out:
            _MEMORY_STORE["bookmarks"][uid_str] = [
                {"font_name": a, "sample_text": b, "saved_date": c} for a, b, c in out
            ]
            return out
    mem_list = _MEMORY_STORE["bookmarks"].get(uid_str, [])
    return [(d["font_name"], d["sample_text"], d["saved_date"]) for d in mem_list[:15]]


def remove_bookmark_at(user_id: int, idx: int) -> bool:
    uid_str = str(user_id)
    items = get_user_bookmarks(user_id)
    if idx < 0 or idx >= len(items):
        return False
    items.pop(idx)
    _MEMORY_STORE["bookmarks"][uid_str] = [
        {"font_name": a, "sample_text": b, "saved_date": c} for a, b, c in items
    ]
    key = f"{BOT_KEY_PREFIX}:bookmarks:{uid_str}"
    cmds = [["DEL", key]]
    for a, b, c in reversed(items):
        cmds.append(["RPUSH", key, json.dumps({"font_name": a, "sample_text": b, "saved_date": c})])
    redis_pipeline(cmds)
    return True


def clear_all_bookmarks(user_id: int):
    uid_str = str(user_id)
    _MEMORY_STORE["bookmarks"][uid_str] = []
    redis_cmd("DEL", f"{BOT_KEY_PREFIX}:bookmarks:{uid_str}")


def get_user_history(user_id: int):
    uid_str = str(user_id)
    rows_raw = redis_cmd("LRANGE", f"{BOT_KEY_PREFIX}:history:{uid_str}", 0, 9)
    if isinstance(rows_raw, list) and rows_raw:
        out = []
        for r in rows_raw:
            try:
                d = json.loads(r) if isinstance(r, str) else r
                out.append((d.get("action_type", ""), d.get("payload", ""), d.get("timestamp", "")))
            except Exception:
                pass
        if out:
            _MEMORY_STORE["history"][uid_str] = [
                {"action_type": a, "payload": b, "timestamp": c} for a, b, c in out
            ]
            return out
    mem_list = _MEMORY_STORE["history"].get(uid_str, [])
    return [(d["action_type"], d["payload"], d["timestamp"]) for d in mem_list[:10]]


def remove_history_at(user_id: int, idx: int) -> bool:
    uid_str = str(user_id)
    items = get_user_history(user_id)
    if idx < 0 or idx >= len(items):
        return False
    items.pop(idx)
    _MEMORY_STORE["history"][uid_str] = [
        {"action_type": a, "payload": b, "timestamp": c} for a, b, c in items
    ]
    key = f"{BOT_KEY_PREFIX}:history:{uid_str}"
    cmds = [["DEL", key]]
    for a, b, c in reversed(items):
        cmds.append(["RPUSH", key, json.dumps({"action_type": a, "payload": b, "timestamp": c})])
    redis_pipeline(cmds)
    return True


def clear_all_history(user_id: int):
    uid_str = str(user_id)
    _MEMORY_STORE["history"][uid_str] = []
    redis_cmd("DEL", f"{BOT_KEY_PREFIX}:history:{uid_str}")


def get_all_registered_users():
    uids = set(_MEMORY_STORE["user_ids"]) | _read_local_set(USERS_DB_FILE)
    members = redis_cmd("SMEMBERS", f"{SHARED_KEY_PREFIX}:users_set")
    if isinstance(members, list):
        for m in members:
            try:
                uids.add(int(m))
            except Exception:
                pass
    return list(uids)


def save_pending_draft(draft_id: str, draft_data: dict):
    _MEMORY_STORE["drafts"][draft_id] = draft_data
    _MEMORY_STORE["active_draft"] = draft_id
    redis_cmd("HSET", f"{BOT_KEY_PREFIX}:pending_broadcasts", draft_id, json.dumps(draft_data))
    redis_cmd("SET", f"{BOT_KEY_PREFIX}:admin_active_draft", draft_id)


def get_pending_draft(draft_id: str | None = None):
    if not draft_id:
        res = redis_cmd("GET", f"{BOT_KEY_PREFIX}:admin_active_draft")
        draft_id = str(res) if res else _MEMORY_STORE.get("active_draft", "")
    if not draft_id:
        return "", None
    raw = redis_cmd("HGET", f"{BOT_KEY_PREFIX}:pending_broadcasts", str(draft_id))
    if raw:
        try:
            return str(draft_id), json.loads(raw) if isinstance(raw, str) else raw
        except Exception:
            pass
    return str(draft_id), _MEMORY_STORE["drafts"].get(str(draft_id))


def delete_pending_draft(draft_id: str):
    _MEMORY_STORE["drafts"].pop(str(draft_id), None)
    if _MEMORY_STORE.get("active_draft") == str(draft_id):
        _MEMORY_STORE["active_draft"] = ""
    redis_cmd("HDEL", f"{BOT_KEY_PREFIX}:pending_broadcasts", str(draft_id))
    redis_cmd("DEL", f"{BOT_KEY_PREFIX}:admin_active_draft")


def increment_bcast_count() -> int:
    res = redis_cmd("INCR", f"{BOT_KEY_PREFIX}:channel_posts_sent")
    if isinstance(res, int):
        return res
    val = _MEMORY_STORE["counters"].get("bcast_count", 0) + 1
    _MEMORY_STORE["counters"]["bcast_count"] = val
    return val


def get_full_activity_stats() -> dict:
    day_str = get_pkt_now("%Y-%m-%d")
    month_str = get_pkt_now("%Y-%m")
    keys = [
        f"{BOT_KEY_PREFIX}:start_counter", f"{BOT_KEY_PREFIX}:start_monthly:{month_str}", f"{BOT_KEY_PREFIX}:start_daily:{day_str}",
        f"{BOT_KEY_PREFIX}:join_counter", f"{BOT_KEY_PREFIX}:join_monthly:{month_str}", f"{BOT_KEY_PREFIX}:join_daily:{day_str}",
        f"{BOT_KEY_PREFIX}:channel_posts_sent",
    ]
    res = redis_pipeline([["GET", k] for k in keys] + [
        ["SCARD", f"{SHARED_KEY_PREFIX}:users_set"],
        ["SCARD", f"{BOT_KEY_PREFIX}:start_users_set"],
        ["SCARD", f"{BOT_KEY_PREFIX}:join_users_set"],
        ["SCARD", f"{BOT_KEY_PREFIX}:alerts_off_users"],
        ["SCARD", f"{BOT_KEY_PREFIX}:blocked_users_set"],
    ])
    local_u = len(get_all_registered_users())
    if isinstance(res, list) and len(res) == len(keys) + 5:
        vals = [int(x) if (x is not None and str(x).strip().isdigit()) else 0 for x in res]
        total_u = max(vals[7], local_u)
        return {
            "day_str": day_str, "month_str": month_str, "total_users": total_u, "blocked_users": vals[11],
            "start_unique_users": vals[8], "join_unique_users": vals[9], "alerts_active_users": max(0, total_u - vals[10]),
            "start_lifetime": vals[0], "start_monthly": vals[1], "start_daily": vals[2],
            "join_lifetime": vals[3], "join_monthly": vals[4], "join_daily": vals[5],
            "channel_posts_sent": vals[6],
        }
    return {
        "day_str": day_str, "month_str": month_str, "total_users": local_u, "blocked_users": len(get_blocked_users()),
        "start_unique_users": 0, "join_unique_users": 0, "alerts_active_users": local_u,
        "start_lifetime": 0, "start_monthly": 0, "start_daily": 0,
        "join_lifetime": 0, "join_monthly": 0, "join_daily": 0,
        "channel_posts_sent": 0,
    }


# ==========================================
# 🎨 COMPLETE 30 PRO FONTS DICTIONARY
# ==========================================
def _build_alpha_map(upper: str, lower: str, digits: str | None = None) -> dict:
    u_src = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    l_src = "abcdefghijklmnopqrstuvwxyz"
    d_src = "0123456789"
    m = {u_src[i]: upper[i] for i in range(min(len(u_src), len(upper)))}
    m.update({l_src[i]: lower[i] for i in range(min(len(l_src), len(lower)))})
    if digits:
        m.update({d_src[i]: digits[i] for i in range(min(len(d_src), len(digits)))})
    return m


FONTS = {
    "f1": {"name": "𝐁𝐨𝐥𝐝 𝐒𝐞𝐫𝐢𝐟", "map": SERIF_MAP},
    "f2": {"name": "𝐼𝑡𝑎𝑙𝑖𝑐 𝑆𝑒𝑟𝑖𝑓", "map": _build_alpha_map("𝐴𝐵𝐶𝐷𝐸𝐹𝐺𝐻𝐼𝐽𝐾𝐿𝑀𝑁𝑂𝑃𝑄𝑅𝑆𝑇𝑈𝑉𝑊𝑋𝑌𝑍", "𝑎𝑏𝑐𝑑𝑒𝑓𝑔ℎ𝑖𝑗𝑘𝑙𝑚𝑛𝑜𝑝𝑞𝑟𝑠𝑡𝑢𝑣𝑤𝑥𝑦𝑧")},
    "f3": {"name": "𝘽𝙤𝙡𝙙 𝙄𝙩𝙖𝙡𝙞𝙘", "map": _build_alpha_map("𝘼𝘽𝘾𝘿𝙀𝙁𝙂𝙃𝙄𝙅𝙆𝙇𝙈𝙉𝙊𝙋𝙌𝙍𝙎𝙏𝙐𝙑𝙒𝙓𝙔𝙕", "𝙖𝙗𝙘𝙙𝙚𝙛𝙜𝙝𝙞𝙟𝙠𝙡𝙢𝙣𝙤𝙥𝙦𝙧𝙨𝙩𝙪𝙫𝙬𝙭𝙮𝙯", "𝟬𝟭𝟮𝟯𝟰𝟱𝟲𝟳𝟴𝟵")},
    "f4": {"name": "𝗔𝗯𝗰 𝗕𝗼𝗹𝗱 𝗦𝗮𝗻𝘀", "map": _build_alpha_map("𝗔𝗕𝗖𝗗𝗘𝗙𝗚𝗛𝗜𝗝𝗞𝗟𝗠𝗡𝗢𝗣𝗤𝗥𝗦𝗧𝗨𝗩𝗪𝗫𝗬𝗭", "𝗮𝗯𝗰𝗱𝗲𝗳𝗴𝗵𝗶𝗷𝗸𝗹𝗺𝗻𝗼𝗽𝗾𝗿𝘀𝘁𝘂𝘃𝘄𝘅𝘆𝘇", "𝟶𝟷𝟸𝟹𝟺𝟻𝟼𝟽𝟾𝟿")},
    "f5": {"name": "𝘈𝘣𝘤 𝘐𝘵𝘢𝘭𝘪𝘤 𝘚𝘢𝘯𝘴", "map": _build_alpha_map("𝘈𝘉𝘊𝘋𝘌𝘍𝘎𝘏𝘐𝘑𝘒𝘓𝘔𝘕𝘖𝘗𝘘𝘙𝘚𝘛𝘜𝘝𝘞𝘟𝘠𝘡", "𝘢𝘣𝘤𝘥𝘦𝘧𝘨𝘩𝘪𝘫𝘬𝘭𝘮𝘯𝘰𝘱𝘲𝘳𝘴𝘵𝘶𝘷𝘸𝘹𝘺𝘻")},
    "f6": {"name": "𝘼𝙗𝙘 𝘽𝙤𝙡𝙙 𝙄𝙩𝙖𝙡𝙞𝙘", "map": _build_alpha_map("𝘼𝘽𝘾𝘿𝙀𝙁𝙂𝙃𝙄𝙅𝙆𝙇𝙈𝙉𝙊𝙋𝙌𝙍𝙎𝙏𝙐𝙑𝙒𝙓𝙔𝙕", "𝙖𝙗𝙘𝙙𝙚𝙛𝙜𝙝𝙞𝙟𝙠𝙡𝙢𝙣𝙤𝙥𝙦𝙧𝙨𝙩𝙪𝙫𝙬𝙭𝙮𝙯")},
    "f7": {"name": "𝙼𝚘𝚗𝚘𝚜𝚙𝚊𝚌𝚎", "map": _build_alpha_map("𝙰𝙱𝙲𝙳𝙴𝙵𝙶𝙷𝙸𝙹𝙺𝙻𝙼𝙽𝙾𝙿𝚀𝚁𝚂𝚃𝚄𝚅𝚆𝚇𝚈𝚉", "𝚊𝚋𝚌𝚍𝚎𝚏𝚐𝚑𝚒𝚓𝚔𝚕𝚖𝚗𝚘𝚙𝚚𝚛𝚜𝚝𝚞𝚟𝚠𝚡𝚢𝚣", "𝟶𝟷𝟸𝟹𝟺𝟻𝟼𝟽𝟾𝟿")},
    "f8": {"name": "𝔊𝔬𝔱𝔥𝔦𝔠", "map": _build_alpha_map("𝔄𝔅ℭ𝔇𝔈𝔉𝔊ℌℑ𝔍𝔎𝔏𝔐𝔑𝔒𝔓𝔔ℜ𝔖𝔗𝔘𝔙𝔚𝔛𝔜ℨ", "𝔞𝔟𝔠𝔡𝔢𝔣𝔤𝔥𝔦𝔧𝔨𝔩𝔪𝔫𝔬𝔭𝔮𝔯𝔰𝔱𝔲𝔳𝔴𝔵𝔶𝔷")},
    "f9": {"name": "𝕭𝖔𝖑𝖉 𝕲𝖔𝖙𝔥𝔦ꓮ", "map": _build_alpha_map("𝕬𝕭𝕮𝕯𝕰𝕱𝕲𝕳𝕴𝕵𝕶𝕷𝕸𝕹𝕺𝕻𝕼𝕽𝕾𝕿𝖀𝖁𝖂𝖃𝖄𝖅", "𝖆𝖇𝖈𝖉𝖊𝖋𝖌𝖍𝖎𝖏𝖐𝖑𝖒𝖓𝖔𝖕𝖖𝖗𝖘𝖙𝖚𝖛𝖜𝖝𝖞𝖟")},
    "f10": {"name": "𝒞𝓊𝓇𝓈𝒾𝓋𝑒", "map": _build_alpha_map("𝒜ℬ𝒞𝒟ℰℱ𝒢ℋℐ𝒥𝒦ℒℳ𝒩𝒪𝒫𝒬ℛ𝒮𝒯𝒰𝒱𝒲𝒳𝒴𝒵", "𝒶𝒷𝒸𝒹ℯ𝒻𝑔𝒽𝒾𝒿𝓀𝓁𝓂𝓃ℴ𝓅𝓆𝓇𝓈𝓉𝓊𝓋𝓌𝓍𝓎𝓏")},
    "f11": {"name": "𝓑𝓸𝓵𝓭 𝒞𝓊𝓇𝓈𝒾𝓋𝑒", "map": _build_alpha_map("𝓐𝓑𝓒𝓓𝓔𝓕𝓖𝓗𝓘𝓙𝓚𝓛𝓜𝓝𝓞𝓟𝓠𝓡𝓢𝓣𝓤𝓥𝓦𝓧𝓨𝓩", "𝓪𝓫𝓬𝓭𝓮𝓯𝓰𝓱𝓲𝓳𝓴𝓵𝓶𝓷𝓸𝓹𝓺𝓻𝓼𝓽𝓾𝓿𝔀𝔁𝔂𝔃")},
    "f12": {"name": "🄱🅄🄱🄱🄻🄴 (Filled)", "map": _build_alpha_map("🅐🅑🅒🅓🅔🅕🅖🅗🅘🅙🅚🅛🅜🅝🅞🅟🅠🅡🅢🅣🅤🅥🅦🅧🅨🅩", "🅐🅑🅒🅓🅔🅕🅖🅗🅘🅙🅚🅛🅜🅝🅞🅟🅠🅡🅢🅣🅤🅥🅦🅧🅨🅩", "⓪①②③④⑤⑥⑦⑧⑨")},
    "f13": {"name": "ⓃⓄⓇⓂⒶⓁ ⒸⒾⓇⒸⓁⒺ", "map": _build_alpha_map("ⒶⒷⒸⒹⒺⒻⒼⒽⒾⒿⓀⓁⓂⓃⓄⓅⓆⓇⓈⓉⓊⓋⓌⓍⓎⓏ", "ⓐⓑⓒⓓⓔⓕⓖⓗⓘⓙⓚⓛⓜⓝⓞⓟⓠⓡⓢⓣⓤⓥⓦⓧⓨⓩ", "⓪①②③④⑤⑥⑦⑧⑨")},
    "f14": {"name": "𝕾𝗾𝗎𝖺𝗋𝖾", "map": _build_alpha_map("🄰🄱🄲🄳🄴🄵🄶🄷🄸🄹🄺🄻🄼🄽🄾🄿🅀🅁🅂🅃🅄🅅🅆🅇🅈🅉", "🄰🄱🄲🄳🄴🄵🄶🄷🄸🄹🄺🄻🄼🄽🄾🄿🅀🅁🅂🅃🅄🅅🅆🅇🅈🅉")},
    "f15": {"name": "Sᴍᴀʟʟ Cᴀps", "map": _build_alpha_map("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "ᵃᵇᶜᵈᵉᶠᵍʰⁱʲᵏˡᵐⁿᵒᵖᵠʳˢᵗᵘᵛʷˣʸᶻ")},
    "f16": {"name": "Superscript", "map": _build_alpha_map("ᴬᴮᶜᴰᴱᶠᴳᴴᴵᴶᴷᴸᴹᴺᴼᴾQᴿˢᵀᵁⱽᵂˣʸᶻ", "ᵃᵇᶜᵈᵉᶠᵍʰⁱʲᵏˡᵐⁿᵒᵖᵠʳˢᵗᵘᵛʷˣʸᶻ", "⁰¹²³⁴⁵⁶⁷⁸⁹")},
    "f17": {"name": "Upside Down", "map": _build_alpha_map("∀𐐒Ɔ◖ƎℲפHIſꓘ˥MWNOԀΌᴚS⊥∩ɅMX⅄Z", "ɐqɔpǝɟƃɥᴉɾʞlɯuodbɹsʇnʌʍxʎz", "0⇂ↄƐᔭϛ9ㄥ86")},
    "f18": {"name": "̶S̶t̶r̶i̶k̶e̶t̶h̶r̶o̶u̶g̶h̶", "map": {c: c + "̶" for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"}},
    "f19": {"name": "̳U̳n̳d̳e̳r̳l̳i̳n̳e̳", "map": {c: c + "̲" for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"}},
    "f20": {"name": "Wavy Tilde Text", "map": {c: c + "̃" for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"}},
    "f21": {"name": "AꙄꙄꙀЯƎꓞ", "map": _build_alpha_map("AꓭƆꓷƎꓞⱢHIſꓜꓛWNOꓑꙐꓤꙄꓔꓴɅMX⅄Z", "ɐqɔpǝɟƃɥᴉɾʞlɯuodbɹsʇnʌʍxʎz")},
    "f22": {"name": "AＥＳＴＨＥＴＩＣ", "map": _build_alpha_map("ＡＢＣＤＥＦＧＨＩＪＫＬＭＮＯＰＱＲＳＴＵＶＷＸＹＺ", "ａｂｃｄｅｆｇｈｉｊｋｌｍｎｏｐｑｒｓｔｕｖｗｘｙｚ", "０１２３４５６７８９")},
    "f23": {"name": "𝕯𝖔𝖚𝖇𝖑𝖊 𝕾𝖙𝖗𝖚𝖈𝖐", "map": _build_alpha_map("𝔸𝔹ℂ𝔻𝔼𝔽𝔾ℍ𝕀𝕁𝕂𝕃𝕄ℕ𝕆ℙℚℝ𝕊𝕋𝕌𝕍𝕎𝕏𝕐ℤ", "𝕒𝕓𝕔𝕕𝕖𝕗𝕘𝕙𝕚𝕛𝕜𝕝𝕞𝕟𝕠𝕡𝕢𝕣𝕤𝕥𝕦𝕧𝕨𝕩𝕪𝕫", "𝟘𝟙𝟚𝟛𝟺𝟝𝟞𝟟𝟠𝟡")},
    "f24": {"name": "Greektastic", "map": _build_alpha_map("ΑΒϹΔΕϜΓΗΙͿΚΛΜΝΟΠϘΡΣΤΥϜΩΧΥΖ", "αβϲδϵϝɣηιϳκλμνοπϙρστυνωχψζ")},
    "f25": {"name": "Glitch Text", "map": {c: c + "̸" for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"}},
    "f26": {"name": "𝕯𝖆𝖗𝖐 𝕬𝖓𝖌𝖊𝖑", "map": _build_alpha_map("𝕬𝕭𝕮𝕯𝕰𝕱𝕲𝕳𝕴𝕵𝕶𝕷𝕸𝕹𝕺𝕻𝕼𝕽𝕾𝕿𝖀𝖁𝖂𝖃𝖄𝖅", "𝖆𝖇𝖈𝖉𝖊𝖋𝖌𝖍𝖎𝖏𝖐𝖑𝖒𝖓𝖔𝖕𝖖𝖗𝖘𝖙𝖚𝖛𝖜𝖝𝖞𝖟", "𝟎𝟏𝟐𝟑𝟒𝟓𝟔𝟕𝟖𝟗")},
    "f27": {"name": "Old English", "map": _build_alpha_map("𝔄𝔅ℭ𝔇𝔈𝔉𝔊ℌℑ𝔍𝔎𝔏𝔐𝔑𝔒𝔓𝔔ℜ𝔖𝔗𝔘𝔙𝔚𝔛𝔜ℨ", "𝔞𝔟𝔠𝔡𝔢𝔣𝔤𝔥𝔦𝔧𝔨𝔩𝔪𝔫𝔬𝔭𝔮𝔯𝔰𝔱𝔲𝔳𝔴𝔵𝔶𝔷")},
    "f28": {"name": "Cyber Square", "map": _build_alpha_map("🄰🄱🄲🄳🄴🄵🄶🄷🄸🄹🄺🄻🄼🄽🄾🄿🅀🅁🅂🅃🅄🅅🅆🅇🅈🅉", "🄰🄱🄲🄳🄴🄵🄶🄷🄸🄹🄺🄻🄼🄽🄾🄿🅀🅁🅂🅃🅄🅅🅆🅇🅈🅉")},
    "f29": {"name": "Royal Script", "map": _build_alpha_map("𝒜ℬ𝒞𝒟ℰℱ𝒢ℋℐ𝒥𝒦ℒℳ𝒩𝒪𝒫𝒬ℛ𝒮𝒯𝒰𝒱𝒲𝒳𝒴𝒵", "𝒶𝒷𝒸𝒹ℯ𝒻𝑔𝒽𝒾𝒿𝓀𝓁𝓂𝓃ℴ𝓅𝓆𝓇𝓈𝓉𝓊𝓋𝓌𝓍𝓎𝓏")},
    "f30": {"name": "Pro Special Bold", "map": SERIF_MAP},
}


def apply_font(text: str, font_key: str) -> str:
    font_data = FONTS.get(font_key)
    if not font_data:
        return text
    return "".join(font_data["map"].get(char, char) for char in text)


def _format_num(i: int) -> str:
    n = i + 1
    digits = "".join(ce(DIGIT_EMOJI_IDS[ch][0], DIGIT_EMOJI_IDS[ch][1]) for ch in str(n))
    return f'{ce(E_ARROW, "➤")} {digits} ┊'


def build_gaming_decor_list(text: str) -> list[str]:
    clean = " ".join(text.strip().split())
    out: list[str] = []

    g_emoji_sym = [
        ("⚔️", "亗『", "』亗", "f26"), ("🎮", "•°•", "•°•", "f15"), ("🔥", "么『", "』么", "f4"),
        ("🔫", "【", "】", "f9"), ("💣", "⚡『", "』⚡", "f3"), ("🛡️", "꧁", "꧂", "f27"),
        ("🎯", "『", "』", "f14"), ("🕹️", "★彡", "彡★", "f28"), ("🧨", "╋", "╋", "f8"),
        ("🩸", "『×", "×』", "f23"), ("🏆", "『★", "★』", "f1"), ("💥", "◈", "◈", "f7"),
        ("⚡", "⧼", "⧽", "f24"), ("🏹", "◄", "►", "f6"), ("🪖", "『▲", "▲』", "f22"),
        ("🚀", "⋘", "⋙", "f5"), ("🚨", "【!", "!】", "f30"), ("💀", "☠『", "』☠", "f26"),
        ("🦾", "『+", "+』", "f12"), ("🎲", "『#", "#』", "f13"),
    ]
    for em, pre, suf, fk in g_emoji_sym:
        out.append(f"{em} {pre} {apply_font(clean, fk)} {suf}")

    g_sym_only = [
        ("亗『", "』亗", "f26"), ("『×", "×』", "f9"), ("【", "】", "f3"),
        ("╋", "╋", "f27"), ("◄", "►", "f4"), ("『▲", "▲』", "f14"),
        ("⋘", "⋙", "f7"), ("⧼", "⧽", "f28"), ("◈", "◈", "f15"),
        ("『#", "#』", "f23"),
    ]
    for pre, suf, fk in g_sym_only:
        out.append(f"{pre} {apply_font(clean, fk)} {suf}")

    g_emoji_only = [
        ("⚔️", "f26"), ("🎮", "f4"), ("🔥", "f3"), ("🔫", "f9"), ("💣", "f27"),
        ("🛡️", "f1"), ("🎯", "f7"), ("🕹️", "f14"), ("🧨", "f28"), ("🩸", "f23"),
        ("🏆", "f6"), ("💥", "f5"), ("⚡", "f22"), ("🏹", "f24"), ("🪖", "f30"),
        ("🚀", "f12"), ("🚨", "f13"), ("💀", "f26"), ("🦾", "f4"), ("🎲", "f3"),
    ]
    for em, fk in g_emoji_only:
        out.append(f"{em} {apply_font(clean, fk)}")

    g_plain_keys = [
        "f26", "f9", "f3", "f4", "f1", "f7", "f14", "f28", "f23", "f6",
        "f5", "f22", "f24", "f30", "f12", "f13", "f27", "f2", "f15", "f25",
    ]
    for fk in g_plain_keys:
        out.append(apply_font(clean, fk))

    return out


def build_stylish_decor_list(text: str) -> list[str]:
    clean = " ".join(text.strip().split())
    out: list[str] = []

    s_emoji_sym = [
        ("🌈", "꧁༺", "༻꧂", "f11"), ("💎", "✧･ﾟ:*", "*:･ﾟ✧", "f1"), ("👑", "꧁", "꧂", "f29"),
        ("✨", "⋆｡°✩", "✩°｡⋆", "f10"), ("🌸", "✿", "✿", "f2"), ("🦋", "༺", "༻", "f11"),
        ("💫", "☾", "☽", "f29"), ("💖", "♡", "♡", "f10"), ("🌟", "✦", "✦", "f2"),
        ("🕊️", "ღ", "ღ", "f11"), ("🌷", "❀", "❀", "f29"), ("🔮", "❖", "❖", "f10"),
        ("🌙", "｡･:*:･ﾟ", "ﾟ･:*:･｡", "f2"), ("☀️", "☼", "☼", "f11"), ("🎀", "˚₊·", "·₊˚", "f29"),
        ("🧸", "༺♡", "♡༻", "f10"), ("🦢", "✧", "✧", "f2"), ("💐", "✽", "✽", "f11"),
        ("🎐", "༄", "༅", "f29"), ("🪷", "❊", "❊", "f10"),
    ]
    for em, pre, suf, fk in s_emoji_sym:
        out.append(f"{em} {pre} {apply_font(clean, fk)} {suf}")

    s_sym_only = [
        ("꧁༺", "༻꧂", "f11"), ("✧･ﾟ:*", "*:･ﾟ✧", "f1"), ("⋆｡°✩", "✩°｡⋆", "f10"),
        ("✿", "✿", "f29"), ("༺", "༻", "f2"), ("☾", "☽", "f11"),
        ("♡", "♡", "f10"), ("✦", "✦", "f29"), ("❖", "❖", "f2"),
        ("｡･:*:･ﾟ", "ﾟ･:*:･｡", "f11"),
    ]
    for pre, suf, fk in s_sym_only:
        out.append(f"{pre} {apply_font(clean, fk)} {suf}")

    s_emoji_only = [
        ("🌈", "f11"), ("💎", "f1"), ("👑", "f29"), ("✨", "f10"), ("🌸", "f2"),
        ("🦋", "f11"), ("💫", "f29"), ("💖", "f10"), ("🌟", "f2"), ("🕊️", "f11"),
        ("🌷", "f29"), ("🔮", "f10"), ("🌙", "f2"), ("☀️", "f11"), ("🎀", "f29"),
        ("🧸", "f10"), ("🦢", "f2"), ("💐", "f11"), ("🎐", "f29"), ("🪷", "f10"),
    ]
    for em, fk in s_emoji_only:
        out.append(f"{em} {apply_font(clean, fk)}")

    s_plain_keys = [
        "f11", "f1", "f29", "f10", "f2", "f16", "f17", "f18", "f19", "f20",
        "f21", "f8", "f5", "f6", "f11", "f1", "f29", "f10", "f2", "f13",
    ]
    for fk in s_plain_keys:
        out.append(apply_font(clean, fk))

    return out


_commands_synced = False


def setup_bot_commands():
    global _commands_synced
    if _commands_synced:
        return
    try:
        commands = [
            types.BotCommand("start", "🚀 𝐒𝐓𝐀𝐑𝐓 𝐓𝐇𝐄 𝐁𝐎𝐓"),
            types.BotCommand("profile", "💎 𝐌𝐘 𝐏𝐑𝐎𝐅𝐈𝐋𝐄"),
            types.BotCommand("saved", "🔖 𝐒𝐀𝐕𝐄𝐃 𝐅𝐎𝐍𝐓𝐒"),
            types.BotCommand("history", "📋 𝐇𝐈𝐒𝐓𝐎𝐑𝐘 𝐋𝐎𝐆𝐒"),
            types.BotCommand("channel", "📢 𝐎𝐅𝐅𝐈𝐂𝐈𝐀𝐋 𝐂𝐇𝐀𝐍𝐍𝐄𝐋"),
            types.BotCommand("contact", "💬 𝐂𝐎𝐍𝐓𝐀𝐂𝐓 𝐎𝐖𝐍𝐄𝐑 👑"),
        ]
        bot.set_my_commands(commands)
        _commands_synced = True
    except Exception as e:
        print(f"set_my_commands error: {e}")


def verify_user_membership(user_id: int) -> bool:
    try:
        member = bot.get_chat_member(CHANNEL_ID, user_id)
        return member.status in ["member", "creator", "administrator", "restricted"]
    except Exception as e:
        print(f"Subscription check error: {e}")
    return False


# ==========================================
# 📊 DATA LOG CHANNEL FUNCTION (SYNCED + FALLBACK)
# ==========================================
def build_log_post_text(
    user,
    channel_name: str,
    counts: dict,
    total_saved: int,
    blocked_cnt: int,
    current_time: str,
    source_action: str,
    is_join: bool,
) -> str:
    username = f"@{user.username}" if user.username else "No Username"
    full_name = f"{user.first_name or ''} {user.last_name or ''}".strip() or "Trader"
    label_title = "𝐑𝐞𝐪𝐮𝐞𝐬𝐭𝐬" if is_join else "𝐒𝐭𝐚𝐫𝐭𝐬"
    return (
        f'{ce(E_FIRE, "🔥")}{ce(E_SKULL, "☠️")} '
        f'𝐌.𝐊 𝐇𝐀𝐂𝐊𝐄𝐑 — 𝐃𝐀𝐓𝐀 𝐋𝐎𝐆 𝐒𝐘𝐒𝐓𝐄𝐌 '
        f'{ce(E_SKULL, "☠️")}{ce(E_FIRE, "🔥")}\n'
        f"━━━━━━•❅•°•❈•°•❅•━━━━━━\n"
        f'{ce(E_BOT, "🤖")} 𝐁𝐨𝐭 𝐍𝐚𝐦𝐞: {h(BOT_NAME)}\n'
        f'{ce(E_CROWN_TOP, "👑")} 𝐁𝐫𝐚𝐧𝐝: {h(BRAND_NAME)}\n'
        f'{ce(E_LOCK, "🆔")} 𝐔𝐬𝐞𝐫 𝐈𝐃: <code>{user.id}</code>\n'
        f'{ce(E_PEOPLE, "🕵🏻‍♂️")} 𝐔𝐬𝐞𝐫𝐧𝐚𝐦𝐞: {h(username)}\n'
        f'{ce(E_STATS, "📛")} 𝐅𝐮𝐥𝐥 𝐍𝐚𝐦𝐞: {h(full_name)}\n'
        f'{ce(E_MEGAPHONE, "📢")} 𝐂𝐡𝐚𝐧𝐧𝐞𝐥: {h(channel_name)}\n'
        f'{ce(E_STATS, "📊")} 𝐓𝐨𝐝𝐚𝐲 {label_title}: <b>#{counts["daily"]}</b>\n'
        f'{ce(E_CALENDAR, "📅")} 𝐌𝐨𝐧𝐭𝐡𝐥𝐲 {label_title}: <b>#{counts["monthly"]}</b>\n'
        f'{ce(E_TROPHY, "🏆")} 𝐋𝐢𝐟𝐞𝐭𝐢𝐦𝐞 {label_title}: <b>#{counts["lifetime"]}</b>\n'
        f'{ce(E_DIAMOND, "💎")} 𝐓𝐨𝐭𝐚𝐥 𝐒𝐚𝐯𝐞𝐝 𝐔𝐬𝐞𝐫𝐬: <b>{total_saved}</b> (Blocked: <b>{blocked_cnt}</b>)\n'
        f'{ce(E_CLOCK, "🕐")} 𝐃𝐚𝐭𝐞 &amp; 𝐓𝐢𝐦𝐞: <b>{h(current_time)}</b>\n'
        f'{ce(E_LIGHTNING, "⚡")} 𝐀𝐜𝐭𝐢𝐨𝐧 𝐒𝐨𝐮𝐫𝐜𝐞: <b>{h(source_action)}</b>\n'
        f"━━━━━━•❅•°•❈•°•❅•━━━━━━\n"
        f'{ce(E_DIAMOND, "💎")} 𝐒𝐘𝐒𝐓𝐄𝐌: <b>ACTIVE &amp; OPERATIONAL</b> {ce(E_LIGHTNING, "⚡")}\n'
        f'{ce(E_FIRE, "🔥")} 𝐁𝐨𝐭: {h(BOT_USERNAME)} {ce(E_SKULL, "☠️")}\n'
        f"━━━━━━•❅•°•❈•°•❅•━━━━━━"
    )


def send_data_to_log_channel(message, source_action: str, source_tag: str = "start"):
    try:
        user = message.from_user
        if not user or not LOG_CHANNEL_ID:
            return

        log_chat_id = int(LOG_CHANNEL_ID)
        user_id = user.id
        username = f"@{user.username}" if user.username else "No Username"
        full_name = f"{user.first_name or ''} {user.last_name or ''}".strip() or "Trader"
        is_join = "Join Request" in source_action
        event_type = "join" if is_join else "start"

        save_user_enterprise(user_id, username, full_name, source_tag=source_tag)
        counts = increment_activity_counters(event_type)
        stats = get_full_activity_stats()
        total_saved = stats["total_users"]
        blocked_cnt = stats["blocked_users"]

        channel_name = "N/A"
        chat_obj = getattr(message, "chat", None)
        if chat_obj and getattr(chat_obj, "type", "") in ["group", "supergroup", "channel"]:
            channel_name = getattr(chat_obj, "title", None) or "Unknown Channel"

        current_time = get_pkt_now("%d %b %Y, %I:%M %p")
        log_msg = build_log_post_text(
            user=user,
            channel_name=channel_name,
            counts=counts,
            total_saved=total_saved,
            blocked_cnt=blocked_cnt,
            current_time=current_time,
            source_action=source_action,
            is_join=is_join,
        )

        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            make_btn("💬 𝐂𝐇𝐀𝐓 𝐖𝐈𝐓𝐇 𝐔𝐒𝐄𝐑", style="primary", icon_id=E_CHAT, url=f"tg://user?id={user_id}"),
            make_btn("🤖 𝐎𝐏𝐄𝐍 𝐓𝐇𝐄 𝐁𝐎𝐓", style="success", icon_id=E_BOT, url=BOT_START_URL),
        )

        photo_file_id = None
        try:
            photos = bot.get_user_profile_photos(user_id=user_id, limit=1)
            if photos.total_count > 0:
                photo_file_id = photos.photos[0][-1].file_id
        except Exception:
            pass

        for normal_only in (False, True):
            try:
                kb = _strip_btn_icons(markup) if normal_only else markup
                msg_text = strip_tg_emoji_to_fallback(log_msg) if normal_only else log_msg
                if photo_file_id:
                    send_photo_safe(log_chat_id, photo_file_id, msg_text, reply_markup=kb, normal_only=normal_only)
                else:
                    bot.send_message(
                        log_chat_id,
                        msg_text + "\n\n⚠️ 𝐔𝐒𝐄𝐑 𝐇𝐀𝐒 𝐍𝐎 𝐏𝐑𝐎𝐅𝐈𝐋𝐄 𝐏𝐇𝐎𝐓𝐎 ☠️",
                        reply_markup=kb,
                        parse_mode="HTML",
                        disable_web_page_preview=True,
                    )
                return
            except Exception as e:
                print(f"M.K HACKER LOG ERROR (normal_only={normal_only}): {e}")
    except Exception as e:
        print(f"M.K HACKER LOG OUTER ERROR: {e}")


@bot.chat_join_request_handler()
def handle_join_request(join_request: types.ChatJoinRequest):
    try:
        class _DummyMsg:
            def __init__(self, user, chat):
                self.from_user = user
                self.chat = chat

        send_data_to_log_channel(_DummyMsg(join_request.from_user, join_request.chat), "Channel Join Request", source_tag="join")
    except Exception as e:
        print(f"Join request error: {e}")


def _build_saved_view(user_id: int):
    bookmarks = get_user_bookmarks(user_id)
    kb = types.InlineKeyboardMarkup(row_width=2)
    if not bookmarks:
        txt = f"{ce(E_BOOKMARK, '🔖')} <b>𝐒𝐀𝐕𝐄𝐃 𝐅𝐎𝐍𝐓 𝐁𝐎𝐎𝐊𝐌𝐀𝐑𝐊𝐒</b>\n━━━━━━━━━━━━━━━━━━━━━━\n\n<b>No saved fonts yet.</b>"
        kb.add(make_btn(return_menu_btn_text(), style="danger", icon_id=E_BACK, callback_data="main_menu"))
        return txt, kb

    txt = f"{ce(E_BOOKMARK, '🔖')} <b>𝐒𝐀𝐕𝐄𝐃 𝐅𝐎𝐍𝐓 𝐁𝐎𝐎𝐊𝐌𝐀𝐑𝐊𝐒</b>\n━━━━━━━━━━━━━━━━━━━━━━\n\n"
    for idx, (name, sample, dt) in enumerate(bookmarks):
        txt += f"{ce(E_STAR_PURP, '✦')} {h(name)} (<b>{h(to_serif(dt))}</b>):\n<code>{h(sample)}</code>\n\n"
        kb.add(make_btn(f"𝐑𝐞𝐦𝐨𝐯𝐞 #{idx + 1}", style="danger", icon_id=E_CROSS_RED, callback_data=f"del_saved:{idx}"))

    kb.add(make_btn("𝐂𝐥𝐞𝐚𝐫 𝐀𝐥𝐥", style="danger", icon_id=E_WARN_RED, callback_data="clear_saved"))
    kb.add(make_btn(return_menu_btn_text(), style="danger", icon_id=E_BACK, callback_data="main_menu"))
    return txt, kb


def _build_history_view(user_id: int):
    rows = get_user_history(user_id)
    kb = types.InlineKeyboardMarkup(row_width=2)
    if not rows:
        txt = f"{ce(E_CLIPBOARD, '📋')} <b>𝐀𝐂𝐓𝐈𝐕𝐈𝐓𝐘 𝐇𝐈𝐒𝐓𝐎𝐑𝐘</b>\n━━━━━━━━━━━━━━━━━━━━━━\n\n<b>Your activity history is empty.</b>"
        kb.add(make_btn(return_menu_btn_text(), style="danger", icon_id=E_BACK, callback_data="main_menu"))
        return txt, kb

    txt = f"{ce(E_CLIPBOARD, '📋')} <b>𝐂𝐇𝐑𝐎𝐍𝐎𝐋𝐎𝐆𝐈𝐂𝐀𝐋 𝐀𝐂𝐓𝐈𝐕𝐈𝐓𝐘 𝐇𝐈𝐒𝐓𝐎𝐑𝐘</b>\n━━━━━━━━━━━━━━━━━━━━━━\n\n"
    for idx, (act, payload, ts) in enumerate(rows):
        txt += f"{ce(E_LIGHTNING, '⚡')} {h(act)} [<b>{h(to_serif(ts))}</b>]:\n<code>{h(payload)}</code>\n\n"
        kb.add(make_btn(f"𝐑𝐞𝐦𝐨𝐯𝐞 #{idx + 1}", style="danger", icon_id=E_CROSS_RED, callback_data=f"del_hist:{idx}"))

    kb.add(make_btn("𝐂𝐥𝐞𝐚𝐫 𝐀𝐥𝐥", style="danger", icon_id=E_WARN_RED, callback_data="clear_hist"))
    kb.add(make_btn(return_menu_btn_text(), style="danger", icon_id=E_BACK, callback_data="main_menu"))
    return txt, kb


# ==========================================
# 👑 ADMIN COMMANDS (/stats, /reset_blocked, /set_hook)
# ==========================================
def _is_admin(message) -> bool:
    return bool(message.from_user and ADMIN_USER_ID and message.from_user.id == ADMIN_USER_ID)


def _build_stats_text() -> str:
    st = get_full_activity_stats()
    storage_mode = "Upstash Redis (Permanent)" if redis_enabled() else "Temporary (/tmp)"
    emoji_mode = "Live Custom Digits (0-9) + Fallback Log"
    err_line = f'\n{ce(E_WARN_RED, "⚠️")} <b>Error:</b> Set UPSTASH_REDIS_REST_URL &amp; UPSTASH_REDIS_REST_TOKEN' if LAST_REDIS_ERROR else ""
    day_serif = to_serif(f"{st['day_str']} PKT")
    month_serif = to_serif(st["month_str"])
    return (
        f'{ce(E_CROWN_TOP, "👑")} {bot_title_html()} {ce(E_CROWN_TOP, "👑")}\n\n'
        f'{ce(E_STATS, "📊")} <b>𝐁𝐎𝐓 𝐒𝐓𝐀𝐓𝐈𝐒𝐓𝐈𝐂𝐒 &amp; 𝐀𝐍𝐀𝐋𝐘𝐓𝐈𝐂𝐒</b> {ce(E_STATS, "📊")}\n\n'
        f'{ce(E_DIAMOND, "💎")} 𝐏𝐄𝐑𝐌𝐀𝐍𝐄𝐍𝐓 𝐃𝐀𝐓𝐀𝐁𝐀𝐒𝐄\n'
        f'{ce(E_PEOPLE, "👥")} <b>Saved Users (Permanent):</b> <code>{st["total_users"]}</code>\n'
        f'{ce(E_WARN_RED, "🚫")} <b>Quarantined Blocked:</b> <code>{st["blocked_users"]}</code>\n'
        f'{ce(E_LIGHTNING, "⚡")} <b>Total /start Users:</b> <code>{st["start_unique_users"]}</code>\n'
        f'{ce(E_MEGAPHONE, "📢")} <b>Total Join Users:</b> <code>{st["join_unique_users"]}</code>\n'
        f'{ce(E_BELL, "🔔")} <b>Active Alerts Users:</b> <code>{st["alerts_active_users"]}</code>\n\n'
        f'{ce(E_CALENDAR, "📅")} 𝐃𝐀𝐈𝐋𝐘 (<b>{h(day_serif)}</b>)\n'
        f'• <b>/start:</b> <code>{st["start_daily"]}</code>  |  <b>Join Requests:</b> <code>{st["join_daily"]}</code>\n\n'
        f'{ce(E_CALENDAR, "📅")} 𝐌𝐎𝐍𝐓𝐇𝐋𝐘 (<b>{h(month_serif)}</b>)\n'
        f'• <b>/start:</b> <code>{st["start_monthly"]}</code>  |  <b>Join Requests:</b> <code>{st["join_monthly"]}</code>\n\n'
        f'{ce(E_TROPHY, "🏆")} 𝐋𝐈𝐅𝐄𝐓𝐈𝐌𝐄 (𝐀𝐋𝐋-𝐓𝐈𝐌𝐄)\n'
        f'• <b>/start:</b> <code>{st["start_lifetime"]}</code>  |  <b>Join Requests:</b> <code>{st["join_lifetime"]}</code>\n'
        f'• <b>Auto-Posts Sent:</b> <code>{st["channel_posts_sent"]}</code>\n\n'
        f'{ce(E_SHIELD, "🛡️")} <b>Storage:</b> <b>{h(storage_mode)}</b>\n'
        f'{ce(E_SPARKLES, "✨")} <b>Emoji Engine:</b> <b>{h(emoji_mode)}</b>{err_line}\n'
        f'{ce(E_FIRE, "🔥")} <b>Status:</b> <b>Online &amp; Permanent</b>'
    )


def _build_profile_text(user) -> str:
    user_id = user.id
    username = f"@{user.username}" if user.username else "@MK_HACKER586"
    full_name = f"{user.first_name or ''} {user.last_name or ''}".strip() or "User"
    joined_date, status, conv_count = get_user_profile_data(user_id)
    saved_cnt = len(get_user_bookmarks(user_id))
    hist_cnt = len(get_user_history(user_id))
    sub_ok = "Verified" if verify_user_membership(user_id) else "Not Joined"
    return (
        f"{brand_text_html()}\n"
        f"{ce(E_DIAMOND, '💎')} <b>𝐌𝐘 𝐏𝐑𝐎𝐅𝐈𝐋𝐄 — 𝐕𝐈𝐏 𝐃𝐀𝐒𝐇𝐁𝐎𝐀𝐑𝐃</b> {ce(E_DIAMOND, '💎')}\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"{ce(E_SPARKLES, '✨')} <b>Brand:</b> {brand_text_html()}\n"
        f"{ce(E_PEOPLE, '👤')} <b>Full Name:</b> {h(full_name)}\n"
        f"{ce(E_PEOPLE, '🕵🏻‍♂️')} <b>Username:</b> {h(username)}\n"
        f"{ce(E_CLIPBOARD, '🆔')} <b>User ID:</b> <code>{user_id}</code>\n"
        f"{ce(E_SHIELD, '🛡️')} <b>Channel Status:</b> <b>{h(sub_ok)}</b> {ce(E_CHECK_OK, '✅') if sub_ok == 'Verified' else ce(E_CROSS_RED, '❌')}\n"
        f"{ce(E_CALENDAR, '📅')} <b>Joined:</b> <b>{h(to_serif(joined_date))}</b>\n"
        f"{ce(E_LIGHTNING, '⚡')} <b>Processed Texts:</b> <code>{conv_count}</code>\n"
        f"{ce(E_BOOKMARK, '🔖')} <b>Saved Fonts:</b> <code>{saved_cnt}</code>\n"
        f"{ce(E_CLIPBOARD, '📋')} <b>History Logs:</b> <code>{hist_cnt}</code>\n"
        f"{ce(E_CROWN_VIP, '👑')} <b>VIP Status:</b> <code>{h(status)}</code>\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"{ce(E_PIN, '📌')} <b>𝐂𝐡𝐨𝐨𝐬𝐞 𝐚𝐧 𝐨𝐩𝐭𝐢𝐨𝐧 𝐛𝐞𝐥𝐨𝐰:</b>"
    )


def refresh_stats_markup() -> types.InlineKeyboardMarkup:
    kb = types.InlineKeyboardMarkup()
    kb.add(make_btn("𝐑𝐄𝐅𝐑𝐄𝐒𝐇 𝐒𝐓𝐀𝐓𝐒", style="primary", icon_id=E_ROCKET, callback_data="admin_refresh_stats"))
    return kb


@bot.message_handler(commands=["stats"])
def stats_command(message):
    if not _is_admin(message):
        return
    send_html(message.chat.id, _build_stats_text(), reply_markup=refresh_stats_markup())


@bot.message_handler(commands=["reset_blocked"])
def reset_blocked_command(message):
    if not _is_admin(message):
        return
    restored = reset_blocked_users()
    send_html(message.chat.id, f'{ce(E_CHECK_OK, "✅")} <b>Restored</b> <code>{restored}</code> <b>blocked users back to active list.</b>')


@bot.message_handler(commands=["set_hook"])
def set_hook_command(message):
    if not _is_admin(message):
        return
    parts = (message.text or "").split(maxsplit=1)
    target_url = parts[1].strip() if len(parts) > 1 else WEBHOOK_URL
    try:
        ok = bot.set_webhook(
            url=target_url,
            allowed_updates=["message", "callback_query", "chat_join_request", "channel_post", "edited_channel_post"],
        )
        send_html(
            message.chat.id,
            f'{ce(E_CHECK_OK, "✅")} <b>{brand_text_html()} Webhook Updated!</b>\n'
            f"<b>URL:</b> <code>{h(target_url)}</code>\n"
            f"<b>Result:</b> <code>{ok}</code>",
        )
    except Exception as e:
        send_html(message.chat.id, f'{ce(E_WARN_RED, "⚠️")} <b>Webhook Error:</b> <code>{h(e)}</code>')


# ==========================================
# 🤖 HANDLERS & NAVIGATION LOGIC
# ==========================================
@bot.message_handler(commands=["start"])
def send_welcome(message):
    setup_bot_commands()
    send_data_to_log_channel(message, "Bot /start Command", source_tag="start")
    user_id = message.from_user.id
    user_name = message.from_user.first_name or "User"

    if not verify_user_membership(user_id):
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            make_btn("𝐉𝐎𝐈𝐍 𝐌.𝐊 𝐎𝐅𝐅𝐈𝐂𝐈𝐀𝐋 𝐂𝐇𝐀𝐍𝐍𝐄𝐋", style="success", icon_id=E_MEGAPHONE, url=CHANNEL_INVITE_LINK),
            make_btn("𝐉𝐎𝐈𝐍𝐄𝐃 / 𝐂𝐎𝐍𝐅𝐈𝐑𝐌", style="primary", icon_id=E_CHECK_OK, callback_data="check_join"),
            make_btn(contact_owner_btn_text(), style="danger", icon_id=E_CROWN_TOP, url=OWNER_CONTACT),
        )
        text = (
            f"{ce(E_SPARKLES, '✨')} 𝐇𝐞𝐥𝐥𝐨 {h(user_name)}!\n\n"
            f"{ce(E_SIREN, '🚨')} 𝐒𝐘𝐒𝐓𝐄𝐌 𝐀𝐂𝐂𝐄𝐒𝐒 𝐑𝐄𝐒𝐓𝐑𝐈𝐂𝐓𝐄𝐃\n\n"
            f"{ce(E_LOCK, '🔒')} <b>Join our OFFICIAL CHANNEL to unlock bot access.</b>\n\n"
            f"{ce(E_PIN, '📌')} <b>After joining, click:</b>\n"
            f"{ce(E_CHECK_OK, '✅')} 𝐉𝐎𝐈𝐍𝐄𝐃 / 𝐂𝐎𝐍𝐅𝐈𝐑𝐌"
        )
        send_html(message.chat.id, text, reply_markup=markup)
        return

    show_main_menu(message.chat.id, user_name, message_id=None)


@bot.message_handler(commands=["profile"])
def profile_command(message):
    setup_bot_commands()
    send_data_to_log_channel(message, "Bot /profile Command", source_tag="interaction")
    send_html(message.chat.id, _build_profile_text(message.from_user), reply_markup=profile_menu_markup())


@bot.message_handler(commands=["saved"])
def saved_command(message):
    setup_bot_commands()
    send_data_to_log_channel(message, "Bot /saved Command", source_tag="interaction")
    txt, kb = _build_saved_view(message.from_user.id)
    send_html(message.chat.id, txt, reply_markup=kb)


@bot.message_handler(commands=["history"])
def history_command(message):
    setup_bot_commands()
    send_data_to_log_channel(message, "Bot /history Command", source_tag="interaction")
    txt, kb = _build_history_view(message.from_user.id)
    send_html(message.chat.id, txt, reply_markup=kb)


@bot.message_handler(commands=["channel"])
def channel_command(message):
    setup_bot_commands()
    send_data_to_log_channel(message, "Bot /channel Command", source_tag="interaction")
    markup = types.InlineKeyboardMarkup()
    markup.add(make_btn("𝐌.𝐊 𝐎𝐅𝐅𝐈𝐂𝐈𝐀𝐋 𝐂𝐇𝐀𝐍𝐍𝐄𝐋", style="success", icon_id=E_MEGAPHONE, url=CHANNEL_INVITE_LINK))
    text = (
        f"{ce(E_MEGAPHONE, '📢')} <b>{brand_text_html()} Official Channel</b>\n\n"
        f"{ce(E_SPARKLES, '✨')} 𝐒𝐭𝐚𝐲 𝐂𝐨𝐧𝐧𝐞𝐜𝐭𝐞𝐝 • 𝐒𝐭𝐚𝐲 𝐔𝐩𝐝𝐚𝐭𝐞𝐝\n\n"
        f"{ce(E_FIRE, '🔥')} <b>Get the Latest Updates, New Bot Features, and Exclusive Releases.</b>"
    )
    send_html(message.chat.id, text, reply_markup=markup)


@bot.message_handler(commands=["contact"])
def contact_command(message):
    setup_bot_commands()
    send_data_to_log_channel(message, "Bot /contact Command", source_tag="interaction")
    markup = types.InlineKeyboardMarkup()
    markup.add(make_btn(contact_owner_btn_text(), style="danger", icon_id=E_CROWN_TOP, url=OWNER_CONTACT))
    text = (
        f"{ce(E_CHAT, '💬')} <b>{contact_owner_label()}</b>\n\n"
        f"{ce(E_LIGHTNING, '⚡')} 𝐍𝐞𝐞𝐝 𝐇𝐞𝐥𝐩, 𝐂𝐮𝐬𝐭𝐨𝐦 𝐁𝐨𝐭𝐬, 𝐨𝐫 𝐒𝐮𝐩𝐩𝐨𝐫𝐭?"
    )
    send_html(message.chat.id, text, reply_markup=markup)


@bot.callback_query_handler(func=lambda call: True)
def handle_callbacks(call):
    user_id = call.from_user.id
    user_name = call.from_user.first_name or "User"
    chat_id = call.message.chat.id
    message_id = call.message.message_id
    data = call.data or ""

    if data == "admin_refresh_stats" and user_id == ADMIN_USER_ID:
        bot.answer_callback_query(call.id, "Refreshed!")
        try:
            edit_html(chat_id, message_id, _build_stats_text(), reply_markup=refresh_stats_markup())
        except Exception:
            pass
        return

    if data.startswith("bcast3_cancel:"):
        if user_id != ADMIN_USER_ID:
            return
        draft_id = data.split(":", 1)[1]
        delete_pending_draft(draft_id)
        bot.answer_callback_query(call.id, "Draft cancelled!")
        try:
            edit_html(chat_id, message_id, f"{ce(E_CROSS_RED, '❌')} <b>Draft</b> <code>{h(draft_id)}</code> <b>cancelled.</b>")
        except Exception:
            pass
        return

    if data == "check_join":
        if verify_user_membership(user_id):
            bot.answer_callback_query(call.id, "Access Granted! Welcome.")
            try:
                bot.delete_message(chat_id, message_id)
            except Exception:
                pass
            show_main_menu(chat_id, user_name, message_id=None)
        else:
            bot.answer_callback_query(call.id, "Please join the official channel first!", show_alert=True)

    elif data == "main_menu":
        set_user_state(user_id, None)
        bot.answer_callback_query(call.id)
        show_main_menu(chat_id, user_name, message_id=message_id)

    elif data == "auto_gaming":
        set_user_state(user_id, {"state": "waiting_for_text", "selected_font": "gaming_decor"})
        bot.answer_callback_query(call.id)
        send_html(chat_id, f"{ce(E_GAMING, '🎮')} <b>𝐆𝐚𝐦𝐢𝐧𝐠 𝐏𝐫𝐨 𝐅𝐨𝐧𝐭𝐬 Selected!</b>", reply_markup=return_menu_markup())

    elif data == "auto_stylish":
        set_user_state(user_id, {"state": "waiting_for_text", "selected_font": "stylish_decor"})
        bot.answer_callback_query(call.id)
        send_html(chat_id, f"{ce(E_RAINBOW, '🌈')} <b>𝐒𝐭𝐲𝐥𝐢𝐬𝐡 𝐀𝐮𝐭𝐨 𝐅𝐨𝐧𝐭𝐬 Selected!</b>", reply_markup=return_menu_markup())

    elif data == "save_current_font":
        last_f = get_last_font(user_id)
        if not last_f:
            bot.answer_callback_query(call.id, "Pehle koi font generate karein!", show_alert=True)
            return
        save_font_bookmark(user_id, last_f["font_name"], last_f["converted_text"])
        bot.answer_callback_query(call.id, "Saved!", show_alert=True)

    elif data == "my_account":
        bot.answer_callback_query(call.id)
        acc_text = _build_profile_text(call.from_user)
        try:
            edit_html(chat_id, message_id, acc_text, reply_markup=profile_menu_markup())
        except Exception:
            send_html(chat_id, acc_text, reply_markup=profile_menu_markup())

    elif data == "saved_fonts":
        bot.answer_callback_query(call.id)
        txt, kb = _build_saved_view(user_id)
        try:
            edit_html(chat_id, message_id, txt, reply_markup=kb)
        except Exception:
            send_html(chat_id, txt, reply_markup=kb)

    elif data.startswith("del_saved:"):
        idx = int(data.split(":", 1)[1])
        ok = remove_bookmark_at(user_id, idx)
        bot.answer_callback_query(call.id, "Removed!" if ok else "Already removed")
        txt, kb = _build_saved_view(user_id)
        try:
            edit_html(chat_id, message_id, txt, reply_markup=kb)
        except Exception:
            pass

    elif data == "clear_saved":
        clear_all_bookmarks(user_id)
        bot.answer_callback_query(call.id, "All saved fonts cleared!")
        txt, kb = _build_saved_view(user_id)
        try:
            edit_html(chat_id, message_id, txt, reply_markup=kb)
        except Exception:
            pass

    elif data == "history_logs":
        bot.answer_callback_query(call.id)
        txt, kb = _build_history_view(user_id)
        try:
            edit_html(chat_id, message_id, txt, reply_markup=kb)
        except Exception:
            send_html(chat_id, txt, reply_markup=kb)

    elif data.startswith("del_hist:"):
        idx = int(data.split(":", 1)[1])
        ok = remove_history_at(user_id, idx)
        bot.answer_callback_query(call.id, "Removed!" if ok else "Already removed")
        txt, kb = _build_history_view(user_id)
        try:
            edit_html(chat_id, message_id, txt, reply_markup=kb)
        except Exception:
            pass

    elif data == "clear_hist":
        clear_all_history(user_id)
        bot.answer_callback_query(call.id, "All history cleared!")
        txt, kb = _build_history_view(user_id)
        try:
            edit_html(chat_id, message_id, txt, reply_markup=kb)
        except Exception:
            pass

    elif data in FONTS:
        font_name = FONTS[data]["name"]
        set_user_state(user_id, {"state": "waiting_for_text", "selected_font": data})
        bot.answer_callback_query(call.id)
        send_html(
            chat_id,
            f"{ce(E_SPARKLES, '✨')} <b>𝐒𝐞𝐥𝐞𝐜𝐭𝐞𝐝 𝐒𝐭𝐲𝐥𝐞:</b> {h(font_name)}\n\n"
            f"{ce(E_CHAT, '💬')} <b>Please enter your text in English here for instant conversion!</b>",
            reply_markup=return_menu_markup(),
        )


def show_main_menu(chat_id: int, user_name: str, message_id=None):
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        make_btn("𝐌𝐲 𝐏𝐫𝐨𝐟𝐢𝐥𝐞", style="primary", icon_id=E_DIAMOND, callback_data="my_account"),
        make_btn("𝐒𝐚𝐯𝐞𝐝 𝐅𝐨𝐧𝐭𝐬", style="success", icon_id=E_BOOKMARK, callback_data="saved_fonts"),
    )
    markup.add(
        make_btn("𝐇𝐢𝐬𝐭𝐨𝐫𝐲 𝐋𝐨𝐠𝐬", style="primary", icon_id=E_CLIPBOARD, callback_data="history_logs"),
        make_btn(contact_owner_btn_text(), style="danger", icon_id=E_CROWN_TOP, url=OWNER_CONTACT),
    )
    markup.add(
        make_btn("𝐆𝐚𝐦𝐢𝐧𝐠 𝐏𝐫𝐨 𝐅𝐨𝐧𝐭𝐬", style="danger", icon_id=E_GAMING, callback_data="auto_gaming"),
        make_btn(stylish_fonts_btn_text(), style="success", icon_id=E_RAINBOW, callback_data="auto_stylish"),
    )

    color_cycle = ["primary", "success", "danger"]
    font_buttons = [
        make_btn(data["name"], style=color_cycle[idx % 3], icon_id=E_SPARKLES, callback_data=key)
        for idx, (key, data) in enumerate(FONTS.items())
    ]
    markup.add(*font_buttons)

    menu_text = (
        f"{ce(E_LIGHTNING, '⚡')} {brand_text_html()} {ce(E_LIGHTNING, '⚡')}\n"
        f"{bot_title_html()}\n\n"
        f"{ce(E_SPARKLES, '✨')} 𝐖𝐞𝐥𝐜𝐨𝐦𝐞 𝐁𝐚𝐜𝐤, {h(user_name)}!\n"
        f"{ce(E_DIAMOND, '💎')} 𝐏𝐫𝐞𝐦𝐢𝐮𝐦 𝐅𝐨𝐧𝐭 𝐆𝐞𝐧𝐞𝐫𝐚𝐭𝐨𝐫 𝐈𝐬 𝐑𝐞𝐚𝐝𝐲.\n\n"
        f"{ce(E_CHECK_OK, '✅')} 𝐒𝐘𝐒𝐓𝐄𝐌: <b>ONLINE</b>  |  {ce(E_CROWN_VIP, '👑')} 𝐌𝐎𝐃𝐄: <b>VIP</b>\n\n"
        f"{ce(E_STAR_PURP, '✦')} 𝐒𝐞𝐥𝐞𝐜𝐭 𝐘𝐨𝐮𝐫 𝐅𝐚𝐯𝐨𝐫𝐢𝐭𝐞 𝐅𝐨𝐧𝐭 𝐒𝐭𝐲𝐥𝐞 {ce(E_PIN, '📌')}"
    )

    if message_id:
        try:
            edit_html(chat_id, message_id, menu_text, reply_markup=markup)
            return
        except Exception:
            pass
    send_html(chat_id, menu_text, reply_markup=markup)


# ==========================================
# 📢 BROADCAST 3 REPLY BUTTONS PARSER & DELIVERY
# ==========================================
def _parse_custom_buttons_reply(text: str) -> types.InlineKeyboardMarkup | None:
    color_map = {"red": "danger", "danger": "danger", "green": "success", "success": "success", "blue": "primary", "primary": "primary"}
    kb = types.InlineKeyboardMarkup(row_width=2)
    added = 0
    for line in (text or "").splitlines():
        line = line.strip()
        if not line:
            continue
        if ":" in line:
            line = line.split(":", 1)[1].strip()
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 2:
            continue
        label, url = parts[0], parts[1]
        style = color_map.get(parts[2].lower(), "primary") if len(parts) >= 3 else "primary"
        if url.startswith(("https://", "http://", "tg://")):
            kb.add(make_btn(label, style=style, icon_id=E_ROCKET, url=url))
            added += 1
    return kb if added else None


@bot.message_handler(
    func=lambda m: bool(m.from_user and m.from_user.id == ADMIN_USER_ID and m.reply_to_message and isinstance(m.text, str))
)
def process_bcast3_reply(message):
    draft_id, draft = get_pending_draft()
    if not draft:
        return
    markup = _parse_custom_buttons_reply(message.text)
    if not markup:
        send_html(message.chat.id, f'{ce(E_WARN_RED, "⚠️")} <b>Format galat hai.</b> Use: <code>Btn1: Channel | https://t.me/... | green</code>')
        return
    res = _deliver_to_users(draft["from_chat_id"], draft["message_id"], reply_markup=markup)
    increment_bcast_count()
    delete_pending_draft(draft_id)
    send_html(message.chat.id, _build_bcast_report("Broadcast 3 (Custom)", res))


def _send_chunked_decor_message(chat_id: int, font_name: str, icon: str, items: list[str], post_kb):
    chunk_size = 30
    total_chunks = (len(items) + chunk_size - 1) // chunk_size
    for part_idx in range(total_chunks):
        start = part_idx * chunk_size
        chunk = items[start:start + chunk_size]
        lines = "\n".join(f"{_format_num(start + i)} <code>{h(val)}</code>" for i, val in enumerate(chunk))
        header = f"{ce(E_FIRE, '🔥')} <b>{icon} {h(font_name)} ({part_idx + 1}/{total_chunks})</b> {ce(E_FIRE, '🔥')}\n\n"
        footer = f"\n\n{ce(E_CROWN_TOP, '👑')} <b>𝐁𝐫𝐚𝐧𝐝𝐞𝐝 𝐁𝐲:</b> {brand_text_html()}"
        kb = post_kb if part_idx == total_chunks - 1 else None
        send_html(chat_id, header + lines + footer, reply_markup=kb)


@bot.message_handler(
    func=lambda message: bool(
        message.from_user
        and isinstance(get_user_state(message.from_user.id), dict)
        and get_user_state(message.from_user.id).get("state") == "waiting_for_text"
        and isinstance(message.text, str)
        and not message.text.startswith("/")
    )
)
def generate_font_text(message):
    user_id = message.from_user.id
    user_data = get_user_state(user_id)
    font_key = user_data["selected_font"]
    input_text = message.text
    post_kb = post_return_markup()

    if font_key in ("gaming_decor", "stylish_decor"):
        if font_key == "gaming_decor":
            font_name = "𝐆𝐚𝐦𝐢𝐧𝐠 𝐏𝐫𝐨 𝐅𝐨𝐧𝐭𝐬"
            icon = ce(E_GAMING, "🎮")
            items = build_gaming_decor_list(input_text)
        else:
            font_name = "𝐒𝐭𝐲𝐥𝐢𝐬𝐡 𝐀𝐮𝐭𝐨 𝐅𝐨𝐧𝐭𝐬"
            icon = ce(E_RAINBOW, "🌈")
            items = build_stylish_decor_list(input_text)

        log_activity_enterprise(user_id, f"Generated: {font_name}", items[0][:35])
        set_last_font(user_id, {"font_name": font_name, "converted_text": items[0]})
        _send_chunked_decor_message(message.chat.id, font_name, icon, items, post_kb)
    else:
        font_name = FONTS[font_key]["name"]
        converted_text = apply_font(input_text, font_key)
        log_activity_enterprise(user_id, f"Generated: {font_name}", converted_text[:35])
        set_last_font(user_id, {"font_name": font_name, "converted_text": converted_text})
        response = (
            f"{ce(E_FIRE, '🔥')} <b>𝐆𝐞𝐧𝐞𝐫𝐚𝐭𝐞𝐝 𝐰𝐢𝐭𝐡</b> {h(font_name)} {ce(E_FIRE, '🔥')}\n\n"
            f"<code>{h(converted_text)}</code>\n\n"
            f"{ce(E_CROWN_TOP, '👑')} <b>𝐁𝐫𝐚𝐧𝐝𝐞𝐝 𝐁𝐲:</b> {brand_text_html()}"
        )
        send_html(message.chat.id, response, reply_markup=post_kb)

    set_user_state(user_id, None)


# ==========================================
# 📢 3 BROADCAST CHANNELS HANDLER (PLAIN / FIXED / ASK)
# ==========================================
def _deliver_to_users(from_chat_id: int, message_id: int, reply_markup=None):
    users = get_all_registered_users()
    blocked = get_blocked_users()
    delivered = 0
    failed = 0
    for uid in users:
        if uid in blocked:
            continue
        try:
            bot.copy_message(chat_id=uid, from_chat_id=from_chat_id, message_id=message_id, reply_markup=reply_markup)
            delivered += 1
        except Exception as ex:
            err_s = str(ex).lower()
            if "blocked" in err_s or "forbidden" in err_s:
                mark_user_blocked(uid)
            else:
                failed += 1
    return {"total_saved": len(users), "delivered": delivered, "newly_blocked": len(get_blocked_users()), "failed": failed}


def _build_bcast_report(channel_title: str, res: dict) -> str:
    failed_total = int(res.get("failed", 0)) + int(res.get("newly_blocked", 0))
    return (
        f'{ce(E_CROWN_TOP, "👑")} {bot_title_html()} {ce(E_CROWN_TOP, "👑")}\n\n'
        f'{ce(E_CHECK_OK, "✅")} <b>{brand_text_html()} Auto-Broadcast Delivered!</b>\n'
        f'{ce(E_MEGAPHONE, "📢")} <b>Channel:</b> {h(channel_title)}\n'
        f'{ce(E_PEOPLE, "👥")} <b>Total Saved Users:</b> <code>{res["total_saved"]}</code>\n'
        f'{ce(E_PLANE, "✈️")} <b>Delivered:</b> <code>{res["delivered"]}</code>\n'
        f'{ce(E_WARN_RED, "⚠️")} <b>Blocked/Failed:</b> <code>{failed_total}</code>'
    )


@bot.channel_post_handler(
    func=lambda message: getattr(message, "chat", None)
    and int(message.chat.id) in (
        BROADCAST_CHANNEL_PLAIN_ID,
        BROADCAST_CHANNEL_FIXED_ID,
        BROADCAST_CHANNEL_ASK_ID,
    )
)
def broadcast_posts(message):
    try:
        chat_id = int(message.chat.id)
        title = message.chat.title or BOT_NAME
        if chat_id == BROADCAST_CHANNEL_PLAIN_ID:
            res = _deliver_to_users(chat_id, message.message_id, reply_markup=None)
            increment_bcast_count()
            if ADMIN_USER_ID:
                send_html(ADMIN_USER_ID, _build_bcast_report(title, res))
        elif chat_id == BROADCAST_CHANNEL_FIXED_ID:
            fixed_kb = types.InlineKeyboardMarkup(row_width=2)
            fixed_kb.add(
                make_btn(contact_owner_btn_text(), style="danger", icon_id=E_CROWN_TOP, url=OWNER_CONTACT),
                make_btn("𝐒𝐓𝐀𝐑𝐓 𝐓𝐇𝐄 𝐁𝐎𝐓", style="success", icon_id=E_ROCKET, url=BOT_START_URL),
            )
            res = _deliver_to_users(chat_id, message.message_id, reply_markup=fixed_kb)
            increment_bcast_count()
            if ADMIN_USER_ID:
                send_html(ADMIN_USER_ID, _build_bcast_report(title, res))
        elif chat_id == BROADCAST_CHANNEL_ASK_ID and ADMIN_USER_ID:
            draft_id = f"d{int(message.message_id)}"
            save_pending_draft(draft_id, {"from_chat_id": chat_id, "message_id": int(message.message_id)})
            kb = types.InlineKeyboardMarkup()
            kb.add(make_btn("𝐂𝐀𝐍𝐂𝐄𝐋 𝐃𝐑𝐀𝐅𝐓", style="danger", icon_id=E_CROSS_RED, callback_data=f"bcast3_cancel:{draft_id}"))
            send_html(
                ADMIN_USER_ID,
                f'{ce(E_CROWN_TOP, "👑")} {bot_title_html()} {ce(E_CROWN_TOP, "👑")}\n\n'
                f'{ce(E_BELL, "🔔")} <b>{brand_text_html()} Broadcast 3 Pending Draft</b> (<code>{draft_id}</code>)\n'
                f'{ce(E_MEGAPHONE, "📢")} <b>Channel:</b> {h(title)}\n\n'
                f"Reply mein buttons bhejein:\n<code>Btn1: Channel | {h(CHANNEL_INVITE_LINK)} | green\nBtn2: Owner | {h(OWNER_CONTACT)} | red</code>",
                reply_markup=kb,
            )
    except Exception as e:
        print(f"Broadcast handler error: {e}")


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
        self.wfile.write(f"{BRAND_NAME} - {BOT_NAME} active".encode("utf-8"))


app = handler
