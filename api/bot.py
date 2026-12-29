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


def _safe_int_env(name: str, default: int) -> int:
    raw = os.environ.get(name, "").strip()
    if not raw:
        return default
    try:
        return int(raw)
    except Exception:
        return default


ADMIN_USER_ID = _safe_int_env("ADMIN_USER_ID", 8791893329)
WEBHOOK_URL = os.environ.get("WEBHOOK_URL", "https://mk-hacker-fonts-bot.vercel.app/api/bot").strip()
BOT_KEY_PREFIX = os.environ.get("BOT_KEY_PREFIX", "mk_official_bot").strip()
SHARED_KEY_PREFIX = os.environ.get("SHARED_KEY_PREFIX", "mk_shared_all_bots").strip()

CHANNEL_ID = os.environ.get("VERIFY_CHANNEL_ID", "-1004404606781").strip()
LOG_CHANNEL_ID = _safe_int_env("LOG_CHANNEL_ID", -1004320753506)

BROADCAST_CHANNEL_PLAIN_ID = _safe_int_env("BROADCAST_CHANNEL_PLAIN_ID", -1004322168174)
BROADCAST_CHANNEL_FIXED_ID = _safe_int_env("BROADCAST_CHANNEL_FIXED_ID", -1005852785909)
BROADCAST_CHANNEL_ASK_ID = _safe_int_env("BROADCAST_CHANNEL_ASK_ID", -1005658871985)

CHANNEL_INVITE_LINK = os.environ.get("CHANNEL_LINK", "https://t.me/MK_HACKERR586").strip()
OWNER_CONTACT = os.environ.get("OWNER_LINK", "https://t.me/MK_HACKER586").strip()
BRAND_URL = os.environ.get("BRAND_URL", "https://t.me/MK_HACKER586").strip()
BRAND_NAME = os.environ.get("BRAND_NAME", "😈☠️ 𝗠.𝗞 𝗛𝗔𝗖𝗞𝗘𝗥 ☠️😈").strip()
BOT_NAME = os.environ.get("BOT_NAME", "😈😘么𝐌.𝐊 𝐇𝐀𝐂𝐊𝐄𝐑 𝐅𝐎𝐍𝐓'𝐒 𝐁𝐎𝐓么😘😈").strip()
BOT_USERNAME = os.environ.get("BOT_USERNAME", "@MK_HACKER_FONTS_BOT").strip()
BOT_START_URL = os.environ.get("BOT_START_URL", f"https://t.me/{BOT_USERNAME.lstrip('@')}?start=start").strip()

CUSTOM_EMOJI_MODE = "live_custom_only_bot_normal_log"
LAST_LOG_ERROR = ""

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

NUMBER_MARKERS = [
    "➊ ┊", "➋ ┊", "➌ ┊", "➍ ┊", "➎ ┊", "➏ ┊", "➐ ┊", "➑ ┊", "➒ ┊", "➓ ┊",
    "⓫ ┊", "⓬ ┊", "⓭ ┊", "⓮ ┊", "⓯ ┊", "⓰ ┊", "⓱ ┊", "⓲ ┊", "⓳ ┊", "⓴ ┊",
]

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
# ✨ LIVE CUSTOM EMOJI ENGINE (BOT = LIVE ONLY, LOG = NORMAL)
# ==========================================
PREMIUM_AVAILABLE = True


def ce(emoji_id: str, fallback: str = "") -> str:
    fb = fallback if fallback else "✨"
    return f'<tg-emoji emoji-id="{emoji_id}">{fb}</tg-emoji>'


def strip_tg_emoji_to_fallback(html_text: str) -> str:
    return re.sub(r"<tg-emoji[^>]*>(.*?)</tg-emoji>", r"\1", html_text, flags=re.DOTALL)


def _strip_btn_icons(markup):
    if not markup or not hasattr(markup, "keyboard"):
        return markup
    clean_kb = types.InlineKeyboardMarkup(row_width=1)
    for row in markup.keyboard:
        new_row = []
        for btn in row:
            new_row.append(
                types.InlineKeyboardButton(
                    text=btn.text,
                    callback_data=btn.callback_data,
                    url=btn.url,
                )
            )
        clean_kb.row(*new_row)
    return clean_kb


def brand_text_html() -> str:
    return f'<a href="{h(BRAND_URL)}"><b>{h(BRAND_NAME)}</b></a>'


def bot_title_html() -> str:
    return f"<b>{h(BOT_NAME)}</b>"


def contact_owner_label() -> str:
    return f'{ce(E_CHAT, "💬")} 𝐂𝐎𝐍𝐓𝐀𝐂𝐓 𝐎𝐖𝐍𝐄𝐑 {ce(E_CROWN_TOP, "👑")}'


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


def _call_with_markup_fallback(fn, *args, reply_markup=None, **kwargs):
    try:
        return fn(*args, reply_markup=reply_markup, **kwargs)
    except Exception as ex:
        err = str(ex).lower()
        if reply_markup is not None and ("style" in err or "icon_custom_emoji" in err or "button" in err or "parse" in err):
            return fn(*args, reply_markup=_strip_btn_icons(reply_markup), **kwargs)
        raise


def send_html(chat_id: int, text: str, reply_markup=None):
    return _call_with_markup_fallback(
        bot.send_message,
        chat_id,
        text,
        reply_markup=reply_markup,
        parse_mode="HTML",
        disable_web_page_preview=True,
    )


def edit_html(chat_id: int, message_id: int, text: str, reply_markup=None):
    return _call_with_markup_fallback(
        bot.edit_message_text,
        text,
        chat_id,
        message_id,
        reply_markup=reply_markup,
        parse_mode="HTML",
        disable_web_page_preview=True,
    )


def send_photo_safe(chat_id: int, photo_file_id: str, caption: str, reply_markup=None, normal_only: bool = False):
    if normal_only:
        return _call_with_markup_fallback(
            bot.send_photo,
            chat_id=chat_id,
            photo=photo_file_id,
            caption=strip_tg_emoji_to_fallback(caption),
            reply_markup=_strip_btn_icons(reply_markup),
            parse_mode="HTML",
        )
    return _call_with_markup_fallback(
        bot.send_photo,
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


def generated_result_markup(token_id: str) -> types.InlineKeyboardMarkup:
    # Strictly 3 lines, 1 button per line
    kb = types.InlineKeyboardMarkup(row_width=1)
    kb.add(make_btn("𝐒𝐚𝐯𝐞 𝐓𝐡𝐢𝐬 𝐅𝐨𝐧𝐭", style="success", icon_id=E_BOOKMARK, callback_data=f"save_gen:{token_id}"))
    kb.add(make_btn(contact_owner_btn_text(), style="primary", icon_id=E_CHAT, url=OWNER_CONTACT))
    kb.add(make_btn(return_menu_btn_text(), style="danger", icon_id=E_BACK, callback_data="main_menu"))
    return kb


def saved_manage_markup(has_items: bool) -> types.InlineKeyboardMarkup:
    kb = types.InlineKeyboardMarkup(row_width=1)
    if has_items:
        kb.add(make_btn("𝐃𝐞𝐥𝐞𝐭𝐞 𝟏 𝐈𝐭𝐞𝐦", style="primary", icon_id=E_CROSS_RED, callback_data="del_saved_ask"))
        kb.add(make_btn("𝐑𝐞𝐦𝐨𝐯𝐞 𝐀𝐥𝐥", style="danger", icon_id=E_WARN_RED, callback_data="clear_saved_all"))
    kb.add(make_btn(contact_owner_btn_text(), style="success", icon_id=E_CHAT, url=OWNER_CONTACT))
    kb.add(make_btn(return_menu_btn_text(), style="danger", icon_id=E_BACK, callback_data="main_menu"))
    return kb


def history_manage_markup(has_items: bool) -> types.InlineKeyboardMarkup:
    kb = types.InlineKeyboardMarkup(row_width=1)
    if has_items:
        kb.add(make_btn("𝐃𝐞𝐥𝐞𝐭𝐞 𝟏 𝐈𝐭𝐞𝐦", style="primary", icon_id=E_CROSS_RED, callback_data="del_hist_ask"))
        kb.add(make_btn("𝐑𝐞𝐦𝐨𝐯𝐞 𝐀𝐥𝐥", style="danger", icon_id=E_WARN_RED, callback_data="clear_hist_all"))
    kb.add(make_btn(contact_owner_btn_text(), style="success", icon_id=E_CHAT, url=OWNER_CONTACT))
    kb.add(make_btn(return_menu_btn_text(), style="danger", icon_id=E_BACK, callback_data="main_menu"))
    return kb


def profile_menu_markup() -> types.InlineKeyboardMarkup:
    kb = types.InlineKeyboardMarkup(row_width=2)
    kb.add(
        make_btn("𝐒𝐚𝐯𝐞𝐝 𝐅𝐨𝐧𝐭𝐬", style="success", icon_id=E_BOOKMARK, callback_data="saved_fonts"),
        make_btn("𝐇𝐢𝐬𝐭𝐨𝐫𝐲 𝐋𝐨𝐠𝐬", style="primary", icon_id=E_CLIPBOARD, callback_data="history_logs"),
    )
    kb.add(
        make_btn(contact_owner_btn_text(), style="danger", icon_id=E_CHAT, url=OWNER_CONTACT),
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
    "gen_cache": {},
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
        with urllib.request.urlopen(req, timeout=8) as resp:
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
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if isinstance(data, list):
                LAST_REDIS_ERROR = ""
                return [item.get("result") if isinstance(item, dict) else item for item in data]
            return None
    except Exception as e:
        LAST_REDIS_ERROR = str(e)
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

    existing_raw = redis_cmd("GET", user_key)
    if existing_raw:
        try:
            u_data = json.loads(existing_raw) if isinstance(existing_raw, str) else existing_raw
            u_data["username"] = username
            u_data["full_name"] = full_name or u_data.get("full_name", "User")
            redis_cmd("SET", user_key, json.dumps(u_data))
        except Exception:
            pass
    else:
        redis_cmd("SET", user_key, json.dumps({
            "user_id": user_id,
            "username": username,
            "full_name": full_name or "User",
            "joined_date": now_pkt,
            "vip_status": "ELITE",
            "conversions_count": 0,
        }))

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


def _sync_redis_list(key: str, items: list[dict]):
    redis_cmd("DEL", key)
    if items:
        for item in reversed(items):
            redis_cmd("LPUSH", key, json.dumps(item))


def log_activity_enterprise(user_id: int, action: str, payload: str):
    uid_str = str(user_id)
    ts = get_pkt_now()
    entry = {"action_type": action, "payload": payload, "timestamp": ts}
    redis_cmd("LPUSH", f"{BOT_KEY_PREFIX}:history:{uid_str}", json.dumps(entry))
    redis_cmd("LTRIM", f"{BOT_KEY_PREFIX}:history:{uid_str}", 0, 49)
    existing_raw = redis_cmd("GET", f"{BOT_KEY_PREFIX}:user:{uid_str}")
    if existing_raw:
        try:
            u_data = json.loads(existing_raw) if isinstance(existing_raw, str) else existing_raw
            u_data["conversions_count"] = int(u_data.get("conversions_count", 0)) + 1
            redis_cmd("SET", f"{BOT_KEY_PREFIX}:user:{uid_str}", json.dumps(u_data))
        except Exception:
            pass
    _MEMORY_STORE["history"].setdefault(uid_str, []).insert(0, entry)
    _MEMORY_STORE["history"][uid_str] = _MEMORY_STORE["history"][uid_str][:50]
    if uid_str in _MEMORY_STORE["users"]:
        _MEMORY_STORE["users"][uid_str]["conversions_count"] = int(_MEMORY_STORE["users"][uid_str].get("conversions_count", 0)) + 1


def get_user_profile_data(user_id: int):
    uid_str = str(user_id)
    existing_raw = redis_cmd("GET", f"{BOT_KEY_PREFIX}:user:{uid_str}")
    if existing_raw:
        try:
            u_data = json.loads(existing_raw) if isinstance(existing_raw, str) else existing_raw
            return (u_data.get("joined_date", get_pkt_now()), u_data.get("vip_status", "ELITE"), int(u_data.get("conversions_count", 0)))
        except Exception:
            pass
    mem_u = _MEMORY_STORE["users"].get(uid_str)
    if mem_u:
        return (mem_u.get("joined_date", get_pkt_now()), mem_u.get("vip_status", "ELITE"), int(mem_u.get("conversions_count", 0)))
    return (get_pkt_now(), "ELITE", 0)


def save_font_bookmark(user_id: int, name: str, text: str):
    uid_str = str(user_id)
    dt = get_pkt_now("%d %b %Y")
    item = {"font_name": name, "sample_text": text, "saved_date": dt}
    redis_cmd("LPUSH", f"{BOT_KEY_PREFIX}:bookmarks:{uid_str}", json.dumps(item))
    redis_cmd("LTRIM", f"{BOT_KEY_PREFIX}:bookmarks:{uid_str}", 0, 29)
    _MEMORY_STORE["bookmarks"].setdefault(uid_str, []).insert(0, item)
    _MEMORY_STORE["bookmarks"][uid_str] = _MEMORY_STORE["bookmarks"][uid_str][:30]


def get_user_bookmarks_raw(user_id: int) -> list[dict]:
    uid_str = str(user_id)
    rows_raw = redis_cmd("LRANGE", f"{BOT_KEY_PREFIX}:bookmarks:{uid_str}", 0, 29)
    if isinstance(rows_raw, list) and rows_raw:
        out = []
        for r in rows_raw:
            try:
                d = json.loads(r) if isinstance(r, str) else r
                if isinstance(d, dict):
                    out.append({
                        "font_name": d.get("font_name", ""),
                        "sample_text": d.get("sample_text", ""),
                        "saved_date": d.get("saved_date", ""),
                    })
            except Exception:
                pass
        _MEMORY_STORE["bookmarks"][uid_str] = out
        return out
    return list(_MEMORY_STORE["bookmarks"].get(uid_str, []))


def get_user_bookmarks(user_id: int):
    return [(d["font_name"], d["sample_text"], d["saved_date"]) for d in get_user_bookmarks_raw(user_id)[:15]]


def delete_bookmark_at(user_id: int, idx: int) -> bool:
    uid_str = str(user_id)
    items = get_user_bookmarks_raw(user_id)
    if idx < 0 or idx >= len(items):
        return False
    items.pop(idx)
    _MEMORY_STORE["bookmarks"][uid_str] = items
    _sync_redis_list(f"{BOT_KEY_PREFIX}:bookmarks:{uid_str}", items)
    return True


def clear_bookmarks(user_id: int):
    uid_str = str(user_id)
    _MEMORY_STORE["bookmarks"][uid_str] = []
    redis_cmd("DEL", f"{BOT_KEY_PREFIX}:bookmarks:{uid_str}")


def get_user_history_raw(user_id: int) -> list[dict]:
    uid_str = str(user_id)
    rows_raw = redis_cmd("LRANGE", f"{BOT_KEY_PREFIX}:history:{uid_str}", 0, 49)
    if isinstance(rows_raw, list) and rows_raw:
        out = []
        for r in rows_raw:
            try:
                d = json.loads(r) if isinstance(r, str) else r
                if isinstance(d, dict):
                    out.append({
                        "action_type": d.get("action_type", ""),
                        "payload": d.get("payload", ""),
                        "timestamp": d.get("timestamp", ""),
                    })
            except Exception:
                pass
        _MEMORY_STORE["history"][uid_str] = out
        return out
    return list(_MEMORY_STORE["history"].get(uid_str, []))


def get_user_history(user_id: int):
    return [(d["action_type"], d["payload"], d["timestamp"]) for d in get_user_history_raw(user_id)[:15]]


def delete_history_at(user_id: int, idx: int) -> bool:
    uid_str = str(user_id)
    items = get_user_history_raw(user_id)
    if idx < 0 or idx >= len(items):
        return False
    items.pop(idx)
    _MEMORY_STORE["history"][uid_str] = items
    _sync_redis_list(f"{BOT_KEY_PREFIX}:history:{uid_str}", items)
    return True


def clear_history(user_id: int):
    uid_str = str(user_id)
    _MEMORY_STORE["history"][uid_str] = []
    redis_cmd("DEL", f"{BOT_KEY_PREFIX}:history:{uid_str}")


def cache_generated_font(user_id: int, font_name: str, text: str) -> str:
    uid_str = str(user_id)
    bucket = _MEMORY_STORE["gen_cache"].setdefault(uid_str, {})
    token_id = f"g{len(bucket) + 1}_{int(datetime.datetime.now().timestamp()) % 10000}"
    bucket[token_id] = {"font_name": font_name, "text": text}
    if len(bucket) > 25:
        oldest = next(iter(bucket))
        bucket.pop(oldest, None)
    redis_cmd("HSET", f"{BOT_KEY_PREFIX}:gencache:{uid_str}", token_id, json.dumps({"font_name": font_name, "text": text}))
    return token_id


def get_cached_font(user_id: int, token_id: str) -> dict | None:
    uid_str = str(user_id)
    raw = redis_cmd("HGET", f"{BOT_KEY_PREFIX}:gencache:{uid_str}", token_id)
    if raw:
        try:
            return json.loads(raw) if isinstance(raw, str) else raw
        except Exception:
            pass
    return _MEMORY_STORE["gen_cache"].get(uid_str, {}).get(token_id)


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
FONTS = {
    "f1": {"name": "𝐁𝐨𝐥𝐝 𝐒𝐞𝐫𝐢𝐟", "map": SERIF_MAP},
    "f2": {"name": "𝐼𝑡𝑎𝑙𝑖𝑐 𝑆𝑒𝑟𝑖𝑓", "map": {"A": "𝐴", "B": "𝐵", "C": "𝐶", "D": "𝐷", "E": "𝐸", "F": "𝐹", "G": "𝐺", "H": "𝐻", "I": "𝐼", "J": "𝐽", "K": "𝐾", "L": "𝐿", "M": "𝑀", "N": "𝑁", "O": "𝑂", "P": "𝑃", "Q": "𝑄", "R": "𝑅", "S": "𝑆", "T": "𝑇", "U": "𝑈", "V": "𝑉", "W": "𝑊", "X": "𝑋", "Y": "𝑌", "Z": "𝑍", "a": "𝑎", "b": "𝑏", "c": "𝑐", "d": "𝑑", "e": "𝑒", "f": "𝑓", "g": "𝑔", "h": "ℎ", "i": "𝑖", "j": "𝑗", "k": "𝑘", "l": "𝑙", "m": "𝑚", "n": "𝑛", "o": "𝑜", "p": "𝑝", "q": "𝑞", "r": "𝑟", "s": "𝑠", "t": "𝑡", "u": "𝑢", "v": "𝑣", "w": "𝑤", "x": "𝑥", "y": "𝑦", "z": "𝑧", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f3": {"name": "𝘽𝙤𝙡𝙙 𝙄𝙩𝙖𝙡𝙞𝙘", "map": {"A": "𝘼", "B": "𝘽", "C": "𝘾", "D": "𝘿", "E": "𝙀", "F": "𝙁", "G": "𝙂", "H": "𝙃", "I": "𝙄", "J": "𝙅", "K": "𝙆", "L": "𝙇", "M": "𝙈", "N": "𝙉", "O": "𝙊", "P": "𝙋", "Q": "𝙌", "R": "𝙍", "S": "𝙎", "T": "𝙏", "U": "𝙐", "V": "𝙑", "W": "𝙒", "X": "𝓍", "Y": "𝙔", "Z": "𝙕", "a": "𝙖", "b": "𝙗", "c": "𝙘", "d": "𝙙", "e": "𝙚", "f": "𝙛", "g": "𝙜", "h": "𝙝", "i": "𝙞", "j": "𝙟", "k": "𝙠", "l": "𝙡", "m": "𝙢", "n": "𝙣", "o": "𝙤", "p": "𝙥", "q": "𝙦", "r": "𝙧", "s": "𝙨", "t": "𝙩", "u": "𝙪", "v": "𝙫", "w": "𝙬", "x": "𝙭", "y": "𝙮", "z": "𝙯", "0": "𝟬", "1": "𝟭", "2": "𝟮", "3": "𝟯", "4": "𝟰", "5": "𝟱", "6": "𝟲", "7": "𝟳", "8": "𝟴", "9": "𝟵"}},
    "f4": {"name": "𝗔𝗯𝗰 𝗕𝗼𝗹𝗱 𝗦𝗮𝗻𝘀", "map": {"A": "𝗔", "B": "𝗕", "C": "𝗖", "D": "𝗗", "E": "𝗘", "F": "𝗙", "G": "𝗚", "H": "𝗛", "I": "𝗜", "J": "𝗝", "K": "𝗞", "L": "𝗟", "M": "𝗠", "N": "𝗡", "O": "𝗢", "P": "𝗣", "Q": "𝗤", "R": "𝗥", "S": "𝗦", "T": "𝗧", "U": "𝗨", "V": "𝗩", "W": "𝗪", "X": "𝗫", "Y": "𝗬", "Z": "𝗭", "a": "𝗮", "b": "𝗯", "c": "𝗰", "d": "𝗱", "e": "𝗲", "f": "𝗳", "g": "𝗴", "h": "𝗵", "i": "𝗶", "j": "𝗷", "k": "𝗸", "l": "𝗹", "m": "𝗺", "n": "𝗻", "o": "𝗼", "p": "𝗽", "q": "𝗾", "r": "𝗿", "s": "𝘀", "t": "𝘁", "u": "𝘂", "v": "𝘃", "w": "𝘄", "x": "𝘅", "y": "𝘆", "z": "𝘇", "0": "𝟶", "1": "𝟷", "2": "𝟸", "3": "𝟹", "4": "𝟺", "5": "𝟻", "6": "𝟼", "7": "𝟽", "8": "𝟾", "9": "𝟿"}},
    "f5": {"name": "𝘈𝘣𝘤 𝘐𝘵𝘢𝘭𝘪𝘤 𝘚𝘢𝘯𝘴", "map": {"A": "𝘈", "B": "𝘉", "C": "𝘊", "D": "𝘋", "E": "𝘌", "F": "𝘍", "G": "𝘎", "H": "𝘏", "I": "𝘐", "J": "𝘑", "K": "𝘒", "L": "𝘓", "M": "𝘔", "N": "𝘕", "O": "𝘖", "P": "𝘗", "Q": "𝘘", "R": "𝘙", "S": "𝘚", "T": "𝘛", "U": "𝘜", "V": "𝘝", "W": "𝘞", "X": "𝘟", "Y": "𝘠", "Z": "𝘡", "a": "𝘢", "b": "𝘣", "c": "𝘤", "d": "𝘥", "e": "𝘦", "f": "𝘧", "g": "𝘨", "h": "𝘩", "i": "𝘪", "j": "𝘫", "k": "𝘬", "l": "𝘭", "m": "𝘮", "n": "𝘯", "o": "𝘰", "p": "𝘱", "q": "𝘲", "r": "𝘳", "s": "𝘴", "t": "𝘵", "u": "𝘶", "v": "𝘷", "w": "𝘸", "x": "𝘹", "y": "𝘺", "z": "𝘻", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f6": {"name": "𝘼𝙗𝙘 𝘽𝙤𝙡𝙙 𝙄𝙩𝙖𝙡𝙞𝙘", "map": {"A": "𝘼", "B": "𝘽", "C": "𝘾", "D": "𝘿", "E": "𝙀", "F": "𝙁", "G": "𝙂", "H": "𝙃", "I": "𝙄", "J": "𝙅", "K": "𝙆", "L": "𝙇", "M": "𝙈", "N": "𝙉", "O": "𝙊", "P": "𝙋", "Q": "𝙌", "R": "𝙍", "S": "𝙎", "T": "𝙏", "U": "𝙐", "V": "𝙑", "W": "𝙒", "X": "𝓍", "Y": "𝙔", "Z": "𝙕", "a": "𝙖", "b": "𝙗", "c": "𝙘", "d": "𝙙", "e": "𝙚", "f": "𝙛", "g": "𝙜", "h": "𝙝", "i": "𝙞", "j": "𝙟", "k": "𝙠", "l": "𝙡", "m": "𝙢", "n": "𝙣", "o": "𝙤", "p": "𝙥", "q": "𝙦", "r": "𝙧", "s": "𝙨", "t": "𝙩", "u": "𝙪", "v": "𝙫", "w": "𝙬", "x": "𝙭", "y": "𝙮", "z": "𝙯", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f7": {"name": "𝙼𝚘𝚗𝚘𝚜𝚙𝚊𝚌𝚎", "map": {"A": "𝙰", "B": "𝙱", "C": "𝙲", "D": "𝙳", "E": "𝙴", "F": "𝙵", "G": "𝙶", "H": "𝙷", "I": "𝙸", "J": "𝙹", "K": "𝙺", "L": "𝙻", "M": "𝙼", "N": "𝙽", "O": "𝙾", "P": "𝙿", "Q": "𝚀", "R": "𝚁", "S": "𝚂", "T": "𝚃", "U": "𝚄", "V": "𝚅", "W": "𝚆", "X": "𝚇", "Y": "𝚈", "Z": "𝚉", "a": "𝚊", "b": "𝚋", "c": "𝚌", "d": "𝚍", "e": "𝚎", "f": "𝚏", "g": "𝚐", "h": "𝚑", "i": "𝚒", "j": "𝚓", "k": "𝚔", "l": "𝚕", "m": "𝚖", "n": "𝚗", "o": "𝚘", "p": "𝚙", "q": "𝚚", "r": "𝚛", "s": "𝚜", "t": "𝚝", "u": "𝚞", "v": "𝚟", "w": "𝚠", "x": "𝚡", "y": "𝚢", "z": "𝚣", "0": "𝟶", "1": "𝟷", "2": "𝟸", "3": "𝟹", "4": "𝟺", "5": "𝟻", "6": "𝟼", "7": "𝟽", "8": "𝟾", "9": "𝟿"}},
    "f8": {"name": "𝔊𝔬𝔱𝔥𝔦𝔠", "map": {"A": "𝔄", "B": "𝔅", "C": "ℭ", "D": "𝔇", "E": "𝔈", "F": "𝔉", "G": "𝔊", "H": "ℌ", "I": "ℑ", "J": "𝔍", "K": "𝔎", "L": "𝔏", "M": "𝔐", "N": "𝔑", "O": "𝔒", "P": "𝔓", "Q": "𝔔", "R": "ℜ", "S": "𝔖", "T": "𝔗", "U": "𝔘", "V": "𝔙", "W": "𝔚", "X": "𝔛", "Y": "𝔜", "Z": "ℨ", "a": "𝔞", "b": "𝔟", "c": "𝔠", "d": "𝔡", "e": "𝔢", "f": "𝔣", "g": "𝔤", "h": "𝔥", "i": "𝔦", "j": "𝔧", "k": "𝔨", "l": "𝔩", "m": "𝔪", "n": "𝔫", "o": "𝔬", "p": "𝔭", "q": "𝔮", "r": "𝔯", "s": "𝔰", "t": "𝔱", "u": "𝔲", "v": "𝔳", "w": "𝔴", "x": "𝔵", "y": "𝔶", "z": "𝔷", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f9": {"name": "𝕭𝖔𝖑𝖉 𝕲𝖔𝖙𝔥𝔦ꓮ", "map": {"A": "𝕬", "B": "𝕭", "C": "𝕮", "D": "𝕯", "E": "𝕰", "F": "𝕱", "G": "𝕲", "H": "𝕳", "I": "𝕴", "J": "𝕵", "K": "𝕶", "L": "𝕷", "M": "𝕸", "N": "𝕹", "O": "𝕺", "P": "𝕻", "Q": "𝕼", "R": "𝕽", "S": "𝕾", "T": "𝕿", "U": "𝖀", "V": "𝖁", "W": "𝖂", "X": "𝖃", "Y": "𝖄", "Z": "𝖅", "a": "𝖆", "b": "𝖇", "c": "𝖈", "d": "𝖉", "e": "𝖊", "f": "𝖋", "g": "𝖌", "h": "𝖍", "i": "𝖎", "j": "𝖏", "k": "𝖐", "l": "𝖑", "m": "𝖒", "n": "𝖓", "o": "𝖔", "p": "𝖕", "q": "𝖖", "r": "𝖗", "s": "𝖘", "t": "𝖙", "u": "𝖚", "v": "𝖛", "w": "𝜘", "x": "𝝝", "y": "𝖞", "z": "𝖟", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f10": {"name": "𝒞𝓊𝓇𝓈𝒾𝓋𝑒", "map": {"A": "𝒜", "B": "ℬ", "C": "𝒞", "D": "𝒟", "E": "ℰ", "F": "ℱ", "G": "𝒢", "H": "ℋ", "I": "ℐ", "J": "𝒥", "K": "𝒦", "L": "ℒ", "M": "ℳ", "N": "𝒩", "O": "𝒪", "P": "𝒫", "Q": "𝒬", "R": "ℛ", "S": "𝒮", "T": "𝒯", "U": "𝒰", "V": "𝒱", "W": "𝒲", "X": "𝒳", "Y": "𝒴", "Z": "𝒵", "a": "𝒶", "b": "𝒷", "c": "𝒸", "d": "𝒹", "e": "ℯ", "f": "𝒻", "g": "𝑔", "h": "𝒽", "i": "𝒾", "j": "𝒿", "k": "𝓀", "l": "𝓁", "m": "𝓂", "n": "𝓃", "o": "ℴ", "p": "𝓅", "q": "𝓆", "r": "𝓇", "s": "𝓈", "t": "𝓉", "u": "𝓊", "v": "𝓊", "w": "𝓌", "x": "𝓍", "y": "𝓎", "z": "𝓏", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f11": {"name": "𝓑𝓸𝓵𝓭 𝒞𝓊𝓇𝓈𝒾𝓋𝑒", "map": {"A": "𝓐", "B": "𝓑", "C": "ℭ", "D": "𝓓", "E": "𝓔", "F": "𝓕", "G": "𝓖", "H": "ℋ", "I": "𝓘", "J": "𝓙", "K": "𝓚", "L": "𝓛", "M": "𝓜", "N": "𝓝", "O": "𝓞", "P": "𝓟", "Q": "𝓠", "R": "ℛ", "S": "𝓢", "T": "𝓣", "U": "𝓤", "V": "𝓥", "W": "𝓦", "X": "𝓧", "Y": "𝓨", "Z": "𝓩", "a": "𝓪", "b": "𝓫", "c": "𝓬", "d": "𝓭", "e": "𝓮", "f": "𝓯", "g": "𝓰", "h": "𝓱", "i": "𝓲", "j": "𝓳", "k": "𝓴", "l": "𝓵", "m": "𝓶", "n": "𝓷", "o": "𝓸", "p": "𝓹", "q": "𝓺", "r": "𝓻", "s": "𝓼", "t": "𝓽", "u": "𝓾", "v": "𝓿", "w": "𝔀", "x": "𝔁", "y": "𝔂", "z": "𝔃", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f12": {"name": "🄱🅄🄱🄱🄻🄴 (Filled)", "map": {"A": "🅐", "B": "🅑", "C": "🅒", "D": "🅓", "E": "🅔", "F": "🅕", "G": "🅖", "H": "🅗", "I": "🅘", "J": "🅙", "K": "🅛", "L": "🅜", "M": "🅝", "N": "🅞", "O": "🅟", "P": "🅠", "Q": "🅡", "R": "🅢", "S": "🅣", "T": "🅤", "U": "🅥", "V": "🅦", "W": "🅧", "X": "🅨", "Y": "🅩", "Z": "🅩", "a": "🅐", "b": "🅑", "c": "🅒", "d": "🅓", "e": "🅔", "f": "🅕", "g": "🅖", "h": "🅗", "i": "🅘", "j": "🅙", "k": "🅛", "l": "🅜", "m": "🅝", "n": "🅞", "o": "🅟", "p": "🅠", "q": "🅡", "r": "🅢", "s": "🅣", "t": "🅤", "u": "🅥", "v": "🅦", "w": "🅧", "x": "🅨", "y": "🅩", "z": "🅩", "0": "⓪", "1": "①", "2": "②", "3": "③", "4": "④", "5": "⑤", "6": "⑥", "7": "⑦", "8": "⑧", "9": "⑨"}},
    "f13": {"name": "ⓃⓄⓇⓂⒶⓁ ⒸⒾⓇⒸⓁⒺ", "map": {"A": "Ⓐ", "B": "Ⓑ", "C": "Ⓒ", "D": "Ⓓ", "E": "Ⓔ", "F": "Ⓕ", "G": "Ⓖ", "H": "Ⓗ", "I": "Ⓘ", "J": "Ⓙ", "K": "Ⓚ", "L": "Ⓛ", "M": "Ⓜ", "N": "Ⓝ", "O": "Ⓞ", "P": "Ⓟ", "Q": "Ⓠ", "R": "Ⓡ", "S": "Ⓢ", "T": "Ⓣ", "U": "Ⓤ", "V": "Ⓥ", "W": "Ⓦ", "X": "Ⓧ", "Y": "Ⓨ", "Z": "Ⓩ", "a": "ⓐ", "b": "ⓑ", "c": "ⓒ", "d": "ⓓ", "e": "ⓔ", "f": "ⓕ", "g": "ⓖ", "h": "ⓗ", "i": "ⓘ", "j": "ⓙ", "k": "ⓚ", "l": "ⓛ", "m": "ⓜ", "n": "ⓝ", "o": "ⓞ", "p": "ⓟ", "q": "ⓠ", "r": "ⓡ", "s": "ⓢ", "t": "ⓣ", "u": "ⓤ", "v": "ⓥ", "w": "ⓦ", "x": "ⓧ", "y": "ⓨ", "z": "ⓩ", "0": "⓪", "1": "①", "2": "②", "3": "③", "4": "④", "5": "⑤", "6": "⑥", "7": "⑦", "8": "⑧", "9": "⑨"}},
    "f14": {"name": "𝕾𝗾𝗎𝖺𝗋𝖾", "map": {"A": "🄰", "B": "🄱", "C": "🄲", "D": "🄳", "E": "🄴", "F": "🄵", "G": "🄶", "H": "🄷", "I": "🄸", "J": "🄹", "K": "🄺", "L": "🄻", "M": "🄼", "N": "🄽", "O": "🄾", "P": "🄿", "Q": "🅀", "R": "🅁", "S": "🅂", "T": "🅃", "U": "🅄", "V": "🅅", "W": "🅆", "X": "🅇", "Y": "🅈", "Z": "🅉", "a": "𝖆", "b": "𝖇", "c": "𝖈", "d": "𝖉", "e": "𝖊", "f": "𝖋", "g": "𝖌", "h": "𝖍", "i": "𝖎", "j": "𝖏", "k": "𝖐", "l": "𝖑", "m": "𝖒", "n": "𝖓", "o": "𝖔", "p": "𝖕", "q": "𝖖", "r": "𝖗", "s": "𝖘", "t": "𝖙", "u": "𝖚", "v": "𝖛", "w": "𝜜", "x": "𝝝", "y": "𝖞", "z": "𝖟", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f15": {"name": "Sᴍᴀʟʟ Cᴀps", "map": {"A": "A", "B": "B", "C": "C", "D": "D", "E": "E", "F": "F", "G": "G", "H": "H", "I": "I", "J": "J", "K": "K", "L": "L", "M": "M", "N": "N", "O": "O", "P": "P", "Q": "Q", "R": "R", "S": "S", "T": "T", "U": "U", "V": "V", "W": "W", "X": "X", "Y": "Y", "Z": "Z", "a": "ᵃ", "b": "ᵇ", "c": "ᶜ", "d": "ᵈ", "e": "ᵉ", "f": "ᶠ", "g": "ᵍ", "h": "ʰ", "i": "ᶦ", "j": "ʲ", "k": "ᵏ", "l": "ˡ", "m": "ᵐ", "n": "ⁿ", "o": "ᵒ", "p": "ᵖ", "q": "𐞥", "r": "ʳ", "s": "ˢ", "t": "ᵗ", "u": "ᵘ", "v": "ᵛ", "w": "ʷ", "x": "ˣ", "y": "ʸ", "z": "ᶻ", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f16": {"name": "Superscript", "map": {"A": "ᴬ", "B": "ᴮ", "C": "ᶜ", "D": "ᴰ", "E": "ᴱ", "F": "ᶠ", "G": "ᴳ", "H": "ᴴ", "I": "ᴵ", "J": "ᴶ", "K": "ᴷ", "L": "ᴸ", "M": "ᴹ", "N": "ᴺ", "O": "ᴼ", "P": "ᴾ", "Q": "Q", "R": "ᴿ", "S": "ˢ", "T": "ᵀ", "U": "ᵁ", "V": "ⱽ", "W": "ᵂ", "X": "ˣ", "Y": "ʸ", "Z": "𝒵", "a": "ᵃ", "b": "ᵇ", "c": "ᶜ", "d": "ᵈ", "e": "ᵉ", "f": "ᶠ", "g": "ᵍ", "h": "ʰ", "i": "ᶦ", "j": "ʲ", "k": "ᵏ", "l": "ˡ", "m": "ᵐ", "n": "ⁿ", "o": "ᵒ", "p": "ᵖ", "q": "۹", "r": "ʳ", "s": "ˢ", "t": "ᵗ", "u": "ᵘ", "v": "ᵛ", "w": "ʷ", "x": "ˣ", "y": "ʸ", "z": "ᶻ", "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹"}},
    "f17": {"name": "Upside Down", "map": {"A": "∀", "B": "𐐒", "C": "Ɔ", "D": "◖", "E": "Ǝ", "F": "Ⅎ", "G": "פ", "H": "H", "I": "I", "J": "ſ", "K": "ꓘ", "L": "˥", "M": "W", "N": "N", "O": "O", "P": "Ԁ", "Q": "Ό", "R": "ᴚ", "S": "S", "T": "⊥", "U": "ᑎ", "V": "Ʌ", "W": "M", "X": "X", "Y": "⅄", "Z": "Z", "a": "ɐ", "b": "q", "c": "ɔ", "d": "p", "e": "ǝ", "f": "ɟ", "g": "ƃ", "h": "ɥ", "i": "ᴉ", "j": "ɾ", "k": "ʞ", "l": "l", "m": "ɯ", "n": "u", "o": "o", "p": "d", "q": "b", "r": "ɹ", "s": "s", "t": "ʇ", "u": "n", "v": "ʌ", "w": "ʍ", "x": "x", "y": "ʎ", "z": "z", "0": "0", "1": "⇂", "2": "ↄ", "3": "Ɛ", "4": "ᔭ", "5": "ϛ", "6": "9", "7": "ㄥ", "8": "8", "9": "6"}},
    "f18": {"name": "̶S̶t̶r̶i̶k̶e̶t̶h̶r̶o̶u̶g̶h̶", "map": {c: c + "̶" for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"}},
    "f19": {"name": "̳U̳n̳d̳e̳r̳l̳i̳n̳e̳", "map": {c: c + "̲" for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"}},
    "f20": {"name": "Wavy Tilde Text", "map": {c: c + "̃" for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"}},
    "f21": {"name": "AꙄꙄꙀЯƎꓞ", "map": {"A": "A", "B": "ꓭ", "C": "Ɔ", "D": "ꓷ", "E": "Ǝ", "F": "ꓞ", "G": "Ɫ", "H": "H", "I": "I", "J": "ſ", "K": "ꓜ", "L": "ꓛ", "M": "W", "N": "N", "O": "O", "P": "ꓑ", "Q": "Ꙑ", "R": "ꓤ", "S": "Ꙅ", "T": "ꓔ", "U": "ꓴ", "V": "Ʌ", "W": "M", "X": "ꓫ", "Y": "⅄", "Z": "Z", "a": "ɐ", "b": "q", "c": "ɔ", "d": "p", "e": "ǝ", "f": "ɟ", "g": "ƃ", "h": "ɥ", "i": "ᴉ", "j": "ɾ", "k": "ʞ", "l": "l", "m": "ɯ", "n": "u", "o": "o", "p": "d", "q": "b", "r": "ɹ", "s": "s", "t": "ʇ", "u": "n", "v": "ʌ", "w": "ʍ", "x": "x", "y": "ʎ", "z": "z", "0": "0", "1": "⇂", "2": "ↄ", "3": "Ɛ", "4": "ᔭ", "5": "ϛ", "6": "9", "7": "ㄥ", "8": "8", "9": "6"}},
    "f22": {"name": "AＥＳＴＨＥＴＩＣ", "map": {"A": "Ａ", "B": "Ｂ", "C": "Ｃ", "D": "Ｄ", "E": "Ｅ", "F": "Ｆ", "G": "Ｇ", "H": "Ｈ", "I": "Ｉ", "J": "Ｊ", "K": "Ｋ", "L": "Ｌ", "M": "Ｍ", "N": "Ｎ", "O": "Ｏ", "P": "Ｐ", "Q": "Ｑ", "R": "Ｒ", "S": "Ｓ", "T": "Ｔ", "U": "Ｕ", "V": "Ｖ", "W": "Ｗ", "X": "Ｘ", "Y": "Ｙ", "Z": "Ｚ", "a": "ａ", "b": "ｂ", "c": "ｃ", "d": "ｄ", "e": "ｅ", "f": "ｆ", "g": "ｇ", "h": "ｈ", "i": "ｉ", "j": "ｊ", "k": "ｋ", "l": "ｌ", "m": "ｍ", "n": "ｎ", "o": "ｏ", "p": "ｐ", "q": "ｑ", "r": "ｒ", "s": "ｓ", "t": "ｔ", "u": "ｕ", "v": "ｖ", "w": "ｗ", "x": "ｘ", "y": "ｙ", "z": "ｚ", "0": "０", "1": "１", "2": "２", "3": "３", "4": "４", "5": "５", "6": "６", "7": "７", "8": "８", "9": "９"}},
    "f23": {"name": "𝕯𝖔𝖚𝖇𝖑𝖊 𝕾𝖙𝖗𝖚𝖈𝖐", "map": {"A": "𝔸", "B": "𝔹", "C": "ℂ", "D": "𝔻", "E": "𝔼", "F": "𝔽", "G": "𝔾", "H": "ℍ", "I": "𝕀", "J": "𝕁", "K": "𝕂", "L": "𝕃", "M": "𝕄", "N": "ℕ", "O": "𝕆", "P": "ℙ", "Q": "ℚ", "R": "ℝ", "S": "𝕊", "T": "𝕋", "U": "𝕌", "V": "𝕍", "W": "𝕎", "X": "𝕏", "Y": "𝕐", "Z": "ℤ", "a": "𝕒", "b": "𝕓", "c": "𝕔", "d": "𝕕", "e": "𝕖", "f": "𝕗", "g": "𝕘", "h": "𝕙", "i": "𝕚", "j": "𝕛", "k": "𝕜", "l": "𝕝", "m": "𝕞", "n": "𝕟", "o": "𝕠", "p": "𝕡", "q": "𝕢", "r": "𝕣", "s": "𝕤", "t": "𝕥", "u": "𝕦", "v": "𝕧", "w": "𝕨", "x": "𝕩", "y": "𝕪", "z": "𝕫", "0": "𝟘", "1": "𝟙", "2": "𝟚", "3": "𝟛", "4": "𝟜", "5": "𝟝", "6": "𝟞", "7": "𝟟", "8": "𝟠", "9": "𝟡"}},
    "f24": {"name": "Greektastic", "map": {"A": "Α", "B": "Β", "C": "Ϲ", "D": "Δ", "E": "Ε", "F": "Ϝ", "G": "Γ", "H": "Η", "I": "Ι", "J": "Ϳ", "K": "Κ", "L": "Λ", "M": "Μ", "N": "Ν", "O": "Ο", "P": "Π", "Q": "Ϙ", "R": "Ρ", "S": "Σ", "T": "Τ", "U": "Υ", "V": "Ϝ", "W": "Ω", "X": "Χ", "Y": "Υ", "Z": "Ζ", "a": "α", "b": "β", "c": "ϲ", "d": "δ", "e": "ε", "f": "ϝ", "g": "ɣ", "h": "η", "i": "ι", "j": "ϳ", "k": "κ", "l": "λ", "m": "μ", "n": "ν", "o": "ο", "p": "π", "q": "ϙ", "r": "ρ", "s": "σ", "t": "τ", "u": "υ", "v": "ν", "w": "ω", "x": "χ", "y": "ψ", "z": "ζ", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f25": {"name": "Glitch Text", "map": {c: c + "̸" for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"}},
    "f26": {"name": "𝕯𝖆𝖗𝖐 𝕬𝖓𝖌𝖊𝖑", "map": {"A": "𝕬", "B": "𝕭", "C": "𝕮", "D": "𝕯", "E": "𝕰", "F": "𝕱", "G": "𝕲", "H": "𝕳", "I": "𝕴", "J": "𝕵", "K": "𝕶", "L": "𝕷", "M": "𝕸", "N": "𝕹", "O": "𝕺", "P": "𝕻", "Q": "𝕼", "R": "𝕽", "S": "𝕾", "T": "𝕿", "U": "𝖀", "V": "𝖁", "W": "𝖂", "X": "𝖃", "Y": "𝖄", "Z": "𝖅", "a": "𝖆", "b": "𝖇", "c": "𝖈", "d": "𝖉", "e": "𝖊", "f": "𝖋", "g": "𝖌", "h": "𝖍", "i": "𝖎", "j": "𝖏", "k": "𝖐", "l": "𝖑", "m": "𝖒", "n": "𝖓", "o": "𝖔", "p": "𝖕", "q": "𝖖", "r": "𝖗", "s": "𝖘", "t": "𝖙", "u": "𝖚", "v": "𝖛", "w": "𝖜", "x": "𝖝", "y": "𝖞", "z": "𝖟", "0": "𝟎", "1": "𝟏", "2": "𝟐", "3": "𝟑", "4": "𝟒", "5": "𝟓", "6": "𝟔", "7": "𝟕", "8": "𝟖", "9": "𝟗"}},
    "f27": {"name": "Old English", "map": {"A": "𝔄", "B": "𝔅", "C": "ℭ", "D": "𝔇", "E": "𝔈", "F": "𝔉", "G": "𝔊", "H": "ℌ", "I": "ℑ", "J": "𝔍", "K": "𝔎", "L": "𝔏", "M": "𝔐", "N": "𝔑", "O": "𝔒", "P": "𝔓", "Q": "𝔔", "R": "ℜ", "S": "𝔖", "T": "𝔗", "U": "𝔘", "V": "𝔙", "W": "𝔚", "X": "𝔛", "Y": "𝔜", "Z": "ℨ", "a": "𝔞", "b": "𝔟", "c": "𝔠", "d": "𝔡", "e": "𝔢", "f": "𝔣", "g": "𝔤", "h": "𝔥", "i": "𝔦", "j": "𝔧", "k": "𝔩", "l": "𝔩", "m": "𝔪", "n": "𝔫", "o": "𝔬", "p": "𝔭", "q": "𝔮", "r": "𝔯", "s": "𝔰", "t": "𝔱", "u": "𝔲", "v": "𝔳", "w": "𝔴", "x": "𝔵", "y": "𝔶", "z": "𝔷", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f28": {"name": "Cyber Square", "map": {"A": "🄰", "B": "🄱", "C": "🄲", "D": "🄳", "E": "🄴", "F": "🄵", "G": "🄶", "H": "🄷", "I": "🄸", "J": "🄹", "K": "🄺", "L": "🄻", "M": "🄼", "N": "🄽", "O": "🄾", "P": "🄿", "Q": "🅀", "R": "🅁", "S": "🅂", "T": "🅃", "U": "🅄", "V": "🅅", "W": "🅆", "X": "🅇", "Y": "🅈", "Z": "🅉", "a": "🄰", "b": "🄱", "c": "🄲", "d": "🄳", "e": "🄴", "f": "🄵", "g": "🄶", "h": "🄷", "i": "🄸", "j": "🄹", "k": "🄺", "l": "🄻", "m": "🄼", "n": "🄽", "o": "🄾", "p": "🄿", "q": "🅀", "r": "🅁", "s": "🅂", "t": "🅃", "u": "🅄", "v": "🅅", "w": "🅆", "x": "🅇", "y": "🅈", "z": "🅉", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f29": {"name": "Royal Script", "map": {"A": "𝒜", "B": "ℬ", "C": "𝒞", "D": "𝒟", "E": "ℰ", "F": "ℱ", "G": "𝒢", "H": "ℋ", "I": "ℐ", "J": "𝒥", "K": "𝒦", "L": "ℒ", "M": "ℳ", "N": "𝒩", "O": "𝒪", "P": "𝒫", "Q": "𝒬", "R": "ℛ", "S": "𝒮", "T": "𝒯", "U": "𝒰", "V": "𝒱", "W": "𝒲", "X": "𝒳", "Y": "𝒴", "Z": "𝒵", "a": "𝒶", "b": "𝒷", "c": "𝒸", "d": "𝒹", "e": "ℯ", "f": "𝒻", "g": "𝑔", "h": "𝒽", "i": "𝒾", "j": "𝒿", "k": "𝓀", "l": "𝓁", "m": "𝓂", "n": "𝓃", "o": "ℴ", "p": "𝓅", "q": "𝓆", "r": "𝓇", "s": "𝓈", "t": "𝓉", "u": "𝓊", "v": "𝓉", "w": "𝓌", "x": "𝓍", "y": "𝓎", "z": "𝓏", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}},
    "f30": {"name": "Pro Special Bold", "map": SERIF_MAP},
}


def apply_font(text: str, font_key: str) -> str:
    font_data = FONTS.get(font_key)
    if not font_data:
        return text
    return "".join(font_data["map"].get(char, char) for char in text)


def _format_num(i: int) -> str:
    if 0 <= i < len(NUMBER_MARKERS):
        return NUMBER_MARKERS[i]
    return f"{i + 1:02d} ┊"


def build_gaming_decor_sections(text: str) -> list[tuple[str, str, list[str]]]:
    clean = " ".join(text.strip().split())

    g_emoji_sym = [
        ("⚔️", "亗『", "』亗", "f26"), ("🎮", "•°•", "•°•", "f15"), ("🔥", "么『", "』么", "f4"),
        ("🔫", "【", "】", "f9"), ("💣", "⚡『", "』⚡", "f3"), ("🛡️", "꧁", "꧂", "f27"),
        ("🎯", "『", "』", "f14"), ("🕹️", "★彡", "彡★", "f28"), ("🧨", "╋", "╋", "f8"),
        ("🩸", "『×", "×』", "f23"), ("🏆", "『★", "★』", "f1"), ("💥", "◈", "◈", "f7"),
        ("⚡", "⧼", "⧽", "f24"), ("🏹", "◄", "►", "f6"), ("🪖", "『▲", "▲』", "f22"),
        ("🚀", "⋘", "⋙", "f5"), ("🚨", "【!", "!】", "f30"), ("💀", "☠『", "』☠", "f11"),
        ("🦾", "『+", "+』", "f12"), ("🎲", "『#", "#』", "f13"),
    ]
    sec_emoji_sym = [f"{em} {pre} {apply_font(clean, fk)} {suf}" for em, pre, suf, fk in g_emoji_sym]

    g_sym_only = [
        ("『×", "×』", "f9"), ("【", "】", "f3"), ("╋", "╋", "f27"),
        ("◄", "►", "f4"), ("『▲", "▲』", "f14"), ("⋘", "⋙", "f7"),
        ("⧼", "⧽", "f28"), ("◈", "◈", "f15"), ("『#", "#』", "f23"),
        ("『★", "★』", "f1"),
    ]
    sec_sym_only = [f"{pre} {apply_font(clean, fk)} {suf}" for pre, suf, fk in g_sym_only]

    g_emoji_only = [
        ("⚔️", "f26"), ("🎮", "f4"), ("🔥", "f3"), ("🔫", "f9"), ("💣", "f27"),
        ("🛡️", "f1"), ("🎯", "f7"), ("🕹️", "f14"), ("🧨", "f28"), ("🩸", "f23"),
        ("🏆", "f6"), ("💥", "f5"), ("⚡", "f22"), ("🏹", "f24"), ("🪖", "f30"),
        ("🚀", "f12"), ("🚨", "f13"), ("💀", "f11"), ("🦾", "f10"), ("🎲", "f2"),
    ]
    sec_emoji_only = [f"{em} {apply_font(clean, fk)}" for em, fk in g_emoji_only]

    g_plain_keys = [
        "f1", "f2", "f3", "f4", "f5", "f6", "f7", "f8", "f9", "f10",
        "f11", "f12", "f13", "f14", "f15", "f16", "f17", "f18", "f19", "f20",
    ]
    sec_text_only = [apply_font(clean, fk) for fk in g_plain_keys]

    return [
        ("𝐒𝐞𝐜𝐭𝐢𝐨𝐧 𝟏 — 𝐄𝐦𝐨𝐣𝐢 + 𝐒𝐲𝐦𝐛𝐨𝐥𝐬 (𝟐𝟎)", ce(E_FIRE, ""), sec_emoji_sym),
        ("𝐒𝐞𝐜𝐭𝐢𝐨𝐧 𝟐 — 𝐒𝐲𝐦𝐛𝐨𝐥𝐬 𝐎𝐧𝐥𝐲 (𝟏𝟎)", ce(E_DIAMOND, ""), sec_sym_only),
        ("𝐒𝐞𝐜𝐭𝐢𝐨𝐧 𝟑 — 𝐄𝐦𝐨𝐣𝐢 𝐎𝐧𝐥𝐲 (𝟐𝟎)", ce(E_LIGHTNING, ""), sec_emoji_only),
        ("𝐒𝐞𝐜𝐭𝐢𝐨𝐧 𝟒 — 𝐓𝐞𝐱𝐭 𝐅𝐨𝐧𝐭𝐬 𝐎𝐧𝐥𝐲 (𝟐𝟎)", ce(E_SPARKLES, ""), sec_text_only),
    ]


def build_stylish_decor_sections(text: str) -> list[tuple[str, str, list[str]]]:
    clean = " ".join(text.strip().split())

    s_emoji_sym = [
        ("🌈", "꧁༺", "༻꧂", "f11"), ("💎", "✧･ﾟ:*", "*:･ﾟ✧", "f1"), ("👑", "꧁", "꧂", "f29"),
        ("✨", "⋆｡°✩", "✩°｡⋆", "f10"), ("🌸", "✿", "✿", "f2"), ("🦋", "༺", "༻", "f4"),
        ("💫", "☾", "☽", "f7"), ("💖", "♡", "♡", "f15"), ("🌟", "✦", "✦", "f22"),
        ("🕊️", "ღ", "ღ", "f13"), ("🌷", "❀", "❀", "f14"), ("🔮", "❖", "❖", "f23"),
        ("🌙", "｡･:*:･ﾟ", "ﾟ･:*:･｡", "f6"), ("☀️", "☼", "☼", "f5"), ("🎀", "˚₊·", "·₊˚", "f12"),
        ("🧸", "༺♡", "♡༻", "f8"), ("🦢", "✧", "✧", "f9"), ("💐", "✽", "✽", "f24"),
        ("🎐", "༄", "༅", "f26"), ("🪷", "❊", "❊", "f28"),
    ]
    sec_emoji_sym = [f"{em} {pre} {apply_font(clean, fk)} {suf}" for em, pre, suf, fk in s_emoji_sym]

    s_sym_only = [
        ("✧･ﾟ:*", "*:･ﾟ✧", "f1"), ("⋆｡°✩", "✩°｡⋆", "f10"), ("✿", "✿", "f29"),
        ("༺", "༻", "f2"), ("☾", "☽", "f11"), ("♡", "♡", "f4"),
        ("✦", "✦", "f7"), ("❖", "❖", "f14"), ("｡･:*:･ﾟ", "ﾟ･:*:･｡", "f22"),
        ("˚₊·", "·₊˚", "f23"),
    ]
    sec_sym_only = [f"{pre} {apply_font(clean, fk)} {suf}" for pre, suf, fk in s_sym_only]

    s_emoji_only = [
        ("🌈", "f11"), ("💎", "f1"), ("👑", "f29"), ("✨", "f10"), ("🌸", "f2"),
        ("🦋", "f4"), ("💫", "f7"), ("💖", "f15"), ("🌟", "f22"), ("🕊️", "f13"),
        ("🌷", "f14"), ("🔮", "f23"), ("🌙", "f6"), ("☀️", "f5"), ("🎀", "f12"),
        ("🧸", "f8"), ("🦢", "f9"), ("💐", "f24"), ("🎐", "f26"), ("🪷", "f28"),
    ]
    sec_emoji_only = [f"{em} {apply_font(clean, fk)}" for em, fk in s_emoji_only]

    s_plain_keys = [
        "f1", "f2", "f3", "f4", "f5", "f6", "f7", "f8", "f9", "f10",
        "f11", "f12", "f13", "f14", "f15", "f16", "f22", "f23", "f24", "f29",
    ]
    sec_text_only = [apply_font(clean, fk) for fk in s_plain_keys]

    return [
        ("𝐒𝐞𝐜𝐭𝐢𝐨𝐧 𝟏 — 𝐄𝐦𝐨𝐣𝐢 + 𝐒𝐲𝐦𝐛𝐨𝐥𝐬 (𝟐𝟎)", ce(E_RAINBOW, ""), sec_emoji_sym),
        ("𝐒𝐞𝐜𝐭𝐢𝐨𝐧 𝟐 — 𝐒𝐲𝐦𝐛𝐨𝐥𝐬 𝐎𝐧𝐥𝐲 (𝟏𝟎)", ce(E_DIAMOND, ""), sec_sym_only),
        ("𝐒𝐞𝐜𝐭𝐢𝐨𝐧 𝟑 — 𝐄𝐦𝐨𝐣𝐢 𝐎𝐧𝐥𝐲 (𝟐𝟎)", ce(E_SPARKLES, ""), sec_emoji_only),
        ("𝐒𝐞𝐜𝐭𝐢𝐨𝐧 𝟒 — 𝐓𝐞𝐱𝐭 𝐅𝐨𝐧𝐭𝐬 𝐎𝐧𝐥𝐲 (𝟐𝟎)", ce(E_STAR_PURP, ""), sec_text_only),
    ]


user_state = {}
last_generated_font = {}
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
# 📊 DATA LOG CHANNEL FUNCTION (NORMAL EMOJIS)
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
        f"🔥☠️ 𝐌.𝐊 𝐇𝐀𝐂𝐊𝐄𝐑 — 𝐃𝐀𝐓𝐀 𝐋𝐎𝐆 𝐒𝐘𝐒𝐓𝐄𝐌 ☠️🔥\n"
        f"━━━━━━•❅•°•❈•°•❅•━━━━━━\n"
        f"🤖 𝐁𝐨𝐭 𝐍𝐚𝐦𝐞: {h(BOT_NAME)}\n"
        f"👑 𝐁𝐫𝐚𝐧𝐝: {h(BRAND_NAME)}\n"
        f"🆔 𝐔𝐬𝐞𝐫 𝐈𝐃: <code>{user.id}</code>\n"
        f"🕵🏻‍♂️ 𝐔𝐬𝐞𝐫𝐧𝐚𝐦𝐞: {h(username)}\n"
        f"📛 𝐅𝐮𝐥𝐥 𝐍𝐚𝐦𝐞: {h(full_name)}\n"
        f"📢 𝐂𝐡𝐚𝐧𝐧𝐞𝐥: {h(channel_name)}\n"
        f"📊 𝐓𝐨𝐝𝐚𝐲 {label_title}: <b>#{counts['daily']}</b>\n"
        f"📅 𝐌𝐨𝐧𝐭𝐡𝐥𝐲 {label_title}: <b>#{counts['monthly']}</b>\n"
        f"🏆 𝐋𝐢𝐟𝐞𝐭𝐢𝐦𝐞 {label_title}: <b>#{counts['lifetime']}</b>\n"
        f"💎 𝐓𝐨𝐭𝐚𝐥 𝐒𝐚𝐯𝐞𝐝 𝐔𝐬𝐞𝐫𝐬: <b>{total_saved}</b> (Blocked: <b>{blocked_cnt}</b>)\n"
        f"🕐 𝐃𝐚𝐭𝐞 &amp; 𝐓𝐢𝐦𝐞: <b>{h(current_time)}</b>\n"
        f"⚡ 𝐀𝐜𝐭𝐢𝐨𝐧 𝐒𝐨𝐮𝐫𝐜𝐞: <b>{h(source_action)}</b>\n"
        f"━━━━━━•❅•°•❈•°•❅•━━━━━━\n"
        f"💎 𝐒𝐘𝐒𝐓𝐄𝐌: <b>ACTIVE &amp; OPERATIONAL</b> ⚡\n"
        f"🔥 𝐁𝐨𝐭: {h(BOT_USERNAME)} ☠️\n"
        f"━━━━━━•❅•°•❈•°•❅•━━━━━━"
    )


def send_data_to_log_channel(message, source_action: str, source_tag: str = "start"):
    global LAST_LOG_ERROR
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
            types.InlineKeyboardButton(text="💬 𝐂𝐇𝐀𝐓 𝐖𝐈𝐓𝐇 𝐔𝐒𝐄𝐑", url=f"tg://user?id={user_id}"),
            types.InlineKeyboardButton(text="🤖 𝐎𝐏𝐄𝐍 𝐓𝐇𝐄 𝐁𝐎𝐓", url=BOT_START_URL),
        )

        try:
            photos = bot.get_user_profile_photos(user_id=user_id, limit=1)
            if photos.total_count > 0:
                bot.send_photo(
                    chat_id=log_chat_id,
                    photo=photos.photos[0][-1].file_id,
                    caption=strip_tg_emoji_to_fallback(log_msg),
                    reply_markup=markup,
                    parse_mode="HTML",
                )
                LAST_LOG_ERROR = ""
                return
        except Exception as pe:
            print(f"M.K HACKER LOG PHOTO FALLBACK: {pe}")

        bot.send_message(
            log_chat_id,
            strip_tg_emoji_to_fallback(log_msg) + "\n\n⚠️ 𝐔𝐒𝐄𝐑 𝐇𝐀𝐒 𝐍𝐎 𝐏𝐑𝐎𝐅𝐈𝐋𝐄 𝐏𝐇𝐎𝐓𝐎 ☠️",
            reply_markup=markup,
            parse_mode="HTML",
            disable_web_page_preview=True,
        )
        LAST_LOG_ERROR = ""
    except Exception as e:
        LAST_LOG_ERROR = str(e)
        print(f"M.K HACKER LOG ERROR (chat_id={LOG_CHANNEL_ID}): {e}")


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


# ==========================================
# 👑 ADMIN COMMANDS (/stats, /reset_blocked, /set_hook)
# ==========================================
def _is_admin(message) -> bool:
    return bool(message.from_user and ADMIN_USER_ID and message.from_user.id == ADMIN_USER_ID)


def _build_stats_text() -> str:
    st = get_full_activity_stats()
    storage_mode = "Upstash Redis (Permanent)" if redis_enabled() else "Temporary (/tmp)"
    emoji_mode = "Live Custom Only (Bot) / Normal (Log)"
    err_line = f'\n{ce(E_WARN_RED, "")} <b>Error:</b> Set UPSTASH_REDIS_REST_URL &amp; UPSTASH_REDIS_REST_TOKEN' if LAST_REDIS_ERROR else ""
    log_err_line = f'\n{ce(E_WARN_RED, "")} <b>Log Error:</b> <code>{h(LAST_LOG_ERROR[:120])}</code>' if LAST_LOG_ERROR else ""
    day_serif = to_serif(f"{st['day_str']} PKT")
    month_serif = to_serif(st["month_str"])
    return (
        f'{ce(E_CROWN_TOP, "")} {bot_title_html()} {ce(E_CROWN_TOP, "")}\n\n'
        f'{ce(E_STATS, "")} <b>𝐁𝐎𝐓 𝐒𝐓𝐀𝐓𝐈𝐒𝐓𝐈𝐂𝐒 &amp; 𝐀𝐍𝐀𝐋𝐘𝐓𝐈𝐂𝐒</b> {ce(E_STATS, "")}\n\n'
        f'{ce(E_DIAMOND, "")} 𝐏𝐄𝐑𝐌𝐀𝐍𝐄𝐍𝐓 𝐃𝐀𝐓𝐀𝐁𝐀𝐒𝐄\n'
        f'{ce(E_PEOPLE, "")} <b>Saved Users (Permanent):</b> <code>{st["total_users"]}</code>\n'
        f'{ce(E_WARN_RED, "")} <b>Quarantined Blocked:</b> <code>{st["blocked_users"]}</code>\n'
        f'{ce(E_LIGHTNING, "")} <b>Total /start Users:</b> <code>{st["start_unique_users"]}</code>\n'
        f'{ce(E_MEGAPHONE, "")} <b>Total Join Users:</b> <code>{st["join_unique_users"]}</code>\n'
        f'{ce(E_BELL, "")} <b>Active Alerts Users:</b> <code>{st["alerts_active_users"]}</code>\n\n'
        f'{ce(E_CALENDAR, "")} 𝐃𝐀𝐈𝐋𝐘 (<b>{h(day_serif)}</b>)\n'
        f'• <b>/start:</b> <code>{st["start_daily"]}</code>  |  <b>Join Requests:</b> <code>{st["join_daily"]}</code>\n\n'
        f'{ce(E_CALENDAR, "")} 𝐌𝐎𝐍𝐓𝐇𝐋𝐘 (<b>{h(month_serif)}</b>)\n'
        f'• <b>/start:</b> <code>{st["start_monthly"]}</code>  |  <b>Join Requests:</b> <code>{st["join_monthly"]}</code>\n\n'
        f'{ce(E_TROPHY, "")} 𝐋𝐈𝐅𝐄𝐓𝐈𝐌𝐄 (𝐀𝐋𝐋-𝐓𝐈𝐌𝐄)\n'
        f'• <b>/start:</b> <code>{st["start_lifetime"]}</code>  |  <b>Join Requests:</b> <code>{st["join_lifetime"]}</code>\n'
        f'• <b>Auto-Posts Sent:</b> <code>{st["channel_posts_sent"]}</code>\n\n'
        f'{ce(E_SHIELD, "")} <b>Storage:</b> <b>{h(storage_mode)}</b>\n'
        f'{ce(E_SPARKLES, "")} <b>Emoji Engine:</b> <b>{h(emoji_mode)}</b>{err_line}{log_err_line}\n'
        f'{ce(E_FIRE, "")} <b>Status:</b> <b>Online &amp; Permanent</b>'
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
        f"{ce(E_DIAMOND, '')} <b>𝐌𝐘 𝐏𝐑𝐎𝐅𝐈𝐋𝐄 — 𝐕𝐈𝐏 𝐃𝐀𝐒𝐇𝐁𝐎𝐀𝐑𝐃</b> {ce(E_DIAMOND, '')}\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"{ce(E_SPARKLES, '')} <b>Brand:</b> {brand_text_html()}\n"
        f"{ce(E_PEOPLE, '')} <b>Full Name:</b> {h(full_name)}\n"
        f"{ce(E_PEOPLE, '')} <b>Username:</b> {h(username)}\n"
        f"{ce(E_CLIPBOARD, '')} <b>User ID:</b> <code>{user_id}</code>\n"
        f"{ce(E_SHIELD, '')} <b>Channel Status:</b> <b>{h(sub_ok)}</b> {ce(E_CHECK_OK, '') if sub_ok == 'Verified' else ce(E_CROSS_RED, '')}\n"
        f"{ce(E_CALENDAR, '')} <b>Joined:</b> <b>{h(to_serif(joined_date))}</b>\n"
        f"{ce(E_LIGHTNING, '')} <b>Processed Texts:</b> <code>{conv_count}</code>\n"
        f"{ce(E_BOOKMARK, '')} <b>Saved Fonts:</b> <code>{saved_cnt}</code>\n"
        f"{ce(E_CLIPBOARD, '')} <b>History Logs:</b> <code>{hist_cnt}</code>\n"
        f"{ce(E_CROWN_VIP, '')} <b>VIP Status:</b> <code>{h(status)}</code>\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"{ce(E_PIN, '')} <b>𝐂𝐡𝐨𝐨𝐬𝐞 𝐚𝐧 𝐨𝐩𝐭𝐢𝐨𝐧 𝐛𝐞𝐥𝐨𝐰:</b>"
    )


def _build_saved_text(user_id: int) -> str:
    bookmarks = get_user_bookmarks(user_id)
    if not bookmarks:
        return (
            f"{ce(E_BOOKMARK, '')} <b>𝐒𝐀𝐕𝐄𝐃 𝐅𝐎𝐍𝐓 𝐁𝐎𝐎𝐊𝐌𝐀𝐑𝐊𝐒</b>\n"
            "━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"{ce(E_SPARKLES, '')} <b>𝐍𝐨 𝐬𝐚𝐯𝐞𝐝 𝐟𝐨𝐧𝐭𝐬 𝐲𝐞𝐭.</b>\n"
            f"{ce(E_PIN, '')} <b>𝐀𝐟𝐭𝐞𝐫 𝐠𝐞𝐧𝐞𝐫𝐚𝐭𝐢𝐧𝐠, 𝐭𝐚𝐩 𝐒𝐚𝐯𝐞 𝐓𝐡𝐢𝐬 𝐅𝐨𝐧𝐭.</b>"
        )
    txt = f"{ce(E_BOOKMARK, '')} <b>𝐒𝐀𝐕𝐄𝐃 𝐅𝐎𝐍𝐓 𝐁𝐎𝐎𝐊𝐌𝐀𝐑𝐊𝐒</b>\n━━━━━━━━━━━━━━━━━━━━━━\n\n"
    for idx, (name, sample, dt) in enumerate(bookmarks, start=1):
        txt += (
            f"{ce(E_STAR_PURP, '')} <b>#{idx}</b> — {h(name)} (<b>{h(to_serif(dt))}</b>):\n"
            f"<code>{h(sample)}</code>\n\n"
        )
    txt += f"{ce(E_PIN, '')} <b>𝐓𝐚𝐩 𝐃𝐞𝐥𝐞𝐭𝐞 𝟏 𝐈𝐭𝐞𝐦 𝐭𝐨 𝐫𝐞𝐦𝐨𝐯𝐞 𝐚 𝐬𝐢𝐧𝐠𝐥𝐞 𝐟𝐨𝐧𝐭.</b>"
    return txt


def _build_history_text(user_id: int) -> str:
    rows = get_user_history(user_id)
    if not rows:
        return (
            f"{ce(E_CLIPBOARD, '')} <b>𝐀𝐂𝐓𝐈𝐕𝐈𝐓𝐘 𝐇𝐈𝐒𝐓𝐎𝐑𝐘</b>\n"
            "━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"{ce(E_SPARKLES, '')} <b>𝐘𝐨𝐮𝐫 𝐚𝐜𝐭𝐢𝐯𝐢𝐭𝐲 𝐡𝐢𝐬𝐭𝐨𝐫𝐲 𝐢𝐬 𝐞𝐦𝐩𝐭𝐲.</b>"
        )
    txt = f"{ce(E_CLIPBOARD, '')} <b>𝐂𝐇𝐑𝐎𝐍𝐎𝐋𝐎𝐆𝐈𝐂𝐀𝐋 𝐀𝐂𝐓𝐈𝐕𝐈𝐓𝐘 𝐇𝐈𝐒𝐓𝐎𝐑𝐘</b>\n━━━━━━━━━━━━━━━━━━━━━━\n\n"
    for idx, (act, payload, ts) in enumerate(rows, start=1):
        txt += (
            f"{ce(E_LIGHTNING, '')} <b>#{idx}</b> — {h(act)} [<b>{h(to_serif(ts))}</b>]:\n"
            f"<code>{h(payload)}</code>\n\n"
        )
    txt += f"{ce(E_PIN, '')} <b>𝐓𝐚𝐩 𝐃𝐞𝐥𝐞𝐭𝐞 𝟏 𝐈𝐭𝐞𝐦 𝐭𝐨 𝐫𝐞𝐦𝐨𝐯𝐞 𝐚 𝐬𝐢𝐧𝐠𝐥𝐞 𝐞𝐧𝐭𝐫𝐲.</b>"
    return txt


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
    send_html(message.chat.id, f'{ce(E_CHECK_OK, "")} <b>Restored</b> <code>{restored}</code> <b>blocked users back to active list.</b>')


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
            f'{ce(E_CHECK_OK, "")} <b>{brand_text_html()} Webhook Updated!</b>\n'
            f"<b>URL:</b> <code>{h(target_url)}</code>\n"
            f"<b>Result:</b> <code>{ok}</code>",
        )
    except Exception as e:
        send_html(message.chat.id, f'{ce(E_WARN_RED, "")} <b>Webhook Error:</b> <code>{h(e)}</code>')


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
        markup.add(make_btn("𝐉𝐎𝐈𝐍 𝐌.𝐊 𝐎𝐅𝐅𝐈𝐂𝐈𝐀𝐋 𝐂𝐇𝐀𝐍𝐍𝐄𝐋", style="success", icon_id=E_MEGAPHONE, url=CHANNEL_INVITE_LINK))
        markup.add(make_btn("𝐉𝐎𝐈𝐍𝐄𝐃 / 𝐂𝐎𝐍𝐅𝐈𝐑𝐌", style="primary", icon_id=E_CHECK_OK, callback_data="check_join"))
        markup.add(make_btn(contact_owner_btn_text(), style="danger", icon_id=E_CHAT, url=OWNER_CONTACT))
        text = (
            f"{ce(E_SPARKLES, '')} 𝐇𝐞𝐥𝐥𝐨 {h(user_name)}!\n\n"
            f"{ce(E_SIREN, '')} 𝐒𝐘𝐒𝐓𝐄𝐌 𝐀𝐂𝐂𝐄𝐒𝐒 𝐑𝐄𝐒𝐓𝐑𝐈𝐂𝐓𝐄𝐃\n\n"
            f"{ce(E_LOCK, '')} <b>Join our OFFICIAL CHANNEL to unlock bot access.</b>\n\n"
            f"{ce(E_PIN, '')} <b>After joining, click:</b>\n"
            f"{ce(E_CHECK_OK, '')} 𝐉𝐎𝐈𝐍𝐄𝐃 / 𝐂𝐎𝐍𝐅𝐈𝐑𝐌"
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
    uid = message.from_user.id
    send_html(message.chat.id, _build_saved_text(uid), reply_markup=saved_manage_markup(bool(get_user_bookmarks(uid))))


@bot.message_handler(commands=["history"])
def history_command(message):
    setup_bot_commands()
    send_data_to_log_channel(message, "Bot /history Command", source_tag="interaction")
    uid = message.from_user.id
    send_html(message.chat.id, _build_history_text(uid), reply_markup=history_manage_markup(bool(get_user_history(uid))))


@bot.message_handler(commands=["channel"])
def channel_command(message):
    setup_bot_commands()
    send_data_to_log_channel(message, "Bot /channel Command", source_tag="interaction")
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(make_btn("𝐌.𝐊 𝐎𝐅𝐅𝐈𝐂𝐈𝐀𝐋 𝐂𝐇𝐀𝐍𝐍𝐄𝐋", style="success", icon_id=E_MEGAPHONE, url=CHANNEL_INVITE_LINK))
    text = (
        f"{ce(E_MEGAPHONE, '')} <b>{brand_text_html()} Official Channel</b>\n\n"
        f"{ce(E_SPARKLES, '')} 𝐒𝐭𝐚𝐲 𝐂𝐨𝐧𝐧𝐞𝐜𝐭𝐞𝐝 • 𝐒𝐭𝐚𝐲 𝐔𝐩𝐝𝐚𝐭𝐞𝐝\n\n"
        f"{ce(E_FIRE, '')} <b>Get the Latest Updates, New Bot Features, and Exclusive Releases.</b>"
    )
    send_html(message.chat.id, text, reply_markup=markup)


@bot.message_handler(commands=["contact"])
def contact_command(message):
    setup_bot_commands()
    send_data_to_log_channel(message, "Bot /contact Command", source_tag="interaction")
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(make_btn(contact_owner_btn_text(), style="danger", icon_id=E_CHAT, url=OWNER_CONTACT))
    text = (
        f"{ce(E_CHAT, '')} <b>{contact_owner_label()}</b>\n\n"
        f"{ce(E_LIGHTNING, '')} 𝐍𝐞𝐞𝐝 𝐇𝐞𝐥𝐩, 𝐂𝐮𝐬𝐭𝐨𝐦 𝐁𝐨𝐭𝐬, 𝐨𝐫 𝐒𝐮𝐩𝐩𝐨𝐫𝐭?"
    )
    send_html(message.chat.id, text, reply_markup=markup)


@bot.callback_query_handler(func=lambda call: True)
def handle_callbacks(call):
    user_id = call.from_user.id
    user_name = call.from_user.first_name or "User"
    chat_id = call.message.chat.id
    message_id = call.message.message_id

    if call.data == "admin_refresh_stats" and user_id == ADMIN_USER_ID:
        bot.answer_callback_query(call.id, "Refreshed!")
        try:
            edit_html(chat_id, message_id, _build_stats_text(), reply_markup=refresh_stats_markup())
        except Exception:
            pass
        return

    if call.data.startswith("bcast3_cancel:"):
        if user_id != ADMIN_USER_ID:
            return
        draft_id = call.data.split(":", 1)[1]
        delete_pending_draft(draft_id)
        bot.answer_callback_query(call.id, "Draft cancelled!")
        try:
            edit_html(chat_id, message_id, f"{ce(E_CROSS_RED, '')} <b>Draft</b> <code>{h(draft_id)}</code> <b>cancelled.</b>")
        except Exception:
            pass
        return

    if call.data.startswith("save_gen:"):
        token_id = call.data.split(":", 1)[1]
        item = get_cached_font(user_id, token_id)
        if not item:
            last = last_generated_font.get(user_id)
            if last:
                item = {"font_name": last["font_name"], "text": last["converted_text"]}
        if item:
            save_font_bookmark(user_id, item["font_name"], item["text"])
            bot.answer_callback_query(call.id, "Saved to Saved Fonts!", show_alert=False)
            send_html(
                chat_id,
                f"{ce(E_CHECK_OK, '')} <b>𝐒𝐚𝐯𝐞𝐝 𝐭𝐨 𝐒𝐚𝐯𝐞𝐝 𝐅𝐨𝐧𝐭𝐬!</b>\n<code>{h(item['text'])}</code>",
                reply_markup=saved_manage_markup(True),
            )
        else:
            bot.answer_callback_query(call.id, "Font expired, generate again.", show_alert=True)
        return

    if call.data == "del_saved_ask":
        items = get_user_bookmarks(user_id)
        if not items:
            bot.answer_callback_query(call.id, "Nothing to delete.", show_alert=True)
            return
        user_state[user_id] = {"state": "deleting_saved_index"}
        bot.answer_callback_query(call.id)
        kb = types.InlineKeyboardMarkup(row_width=5)
        btns = [
            make_btn(f"#{i}", style="danger", icon_id=E_CROSS_RED, callback_data=f"rm_saved:{i - 1}")
            for i in range(1, min(len(items), 10) + 1)
        ]
        kb.add(*btns)
        kb.add(make_btn(contact_owner_btn_text(), style="success", icon_id=E_CHAT, url=OWNER_CONTACT))
        kb.add(make_btn(return_menu_btn_text(), style="primary", icon_id=E_BACK, callback_data="saved_fonts"))
        listing = "\n".join(f"<b>#{i}</b> — <code>{h(s[:40])}</code>" for i, (_, s, _) in enumerate(items, start=1))
        send_html(
            chat_id,
            f"{ce(E_PIN, '')} <b>𝐒𝐞𝐥𝐞𝐜𝐭 𝐨𝐫 𝐭𝐲𝐩𝐞 𝐭𝐡𝐞 𝐧𝐮𝐦𝐛𝐞𝐫 𝐭𝐨 𝐫𝐞𝐦𝐨𝐯𝐞:</b>\n\n{listing}",
            reply_markup=kb,
        )
        return

    if call.data.startswith("rm_saved:"):
        idx = int(call.data.split(":", 1)[1])
        user_state[user_id] = None
        ok = delete_bookmark_at(user_id, idx)
        bot.answer_callback_query(call.id, "Removed!" if ok else "Not found")
        try:
            edit_html(chat_id, message_id, _build_saved_text(user_id), reply_markup=saved_manage_markup(bool(get_user_bookmarks(user_id))))
        except Exception:
            send_html(chat_id, _build_saved_text(user_id), reply_markup=saved_manage_markup(bool(get_user_bookmarks(user_id))))
        return

    if call.data == "clear_saved_all":
        clear_bookmarks(user_id)
        bot.answer_callback_query(call.id, "All saved fonts removed!")
        try:
            edit_html(chat_id, message_id, _build_saved_text(user_id), reply_markup=saved_manage_markup(False))
        except Exception:
            send_html(chat_id, _build_saved_text(user_id), reply_markup=saved_manage_markup(False))
        return

    if call.data == "del_hist_ask":
        items = get_user_history(user_id)
        if not items:
            bot.answer_callback_query(call.id, "Nothing to delete.", show_alert=True)
            return
        user_state[user_id] = {"state": "deleting_history_index"}
        bot.answer_callback_query(call.id)
        kb = types.InlineKeyboardMarkup(row_width=5)
        btns = [
            make_btn(f"#{i}", style="danger", icon_id=E_CROSS_RED, callback_data=f"rm_hist:{i - 1}")
            for i in range(1, min(len(items), 10) + 1)
        ]
        kb.add(*btns)
        kb.add(make_btn(contact_owner_btn_text(), style="success", icon_id=E_CHAT, url=OWNER_CONTACT))
        kb.add(make_btn(return_menu_btn_text(), style="primary", icon_id=E_BACK, callback_data="history_logs"))
        listing = "\n".join(f"<b>#{i}</b> — <code>{h(p[:40])}</code>" for i, (_, p, _) in enumerate(items, start=1))
        send_html(
            chat_id,
            f"{ce(E_PIN, '')} <b>𝐒𝐞𝐥𝐞𝐜𝐭 𝐨𝐫 𝐭𝐲𝐩𝐞 𝐭𝐡𝐞 𝐧𝐮𝐦𝐛𝐞𝐫 𝐭𝐨 𝐫𝐞𝐦𝐨𝐯𝐞:</b>\n\n{listing}",
            reply_markup=kb,
        )
        return

    if call.data.startswith("rm_hist:"):
        idx = int(call.data.split(":", 1)[1])
        user_state[user_id] = None
        ok = delete_history_at(user_id, idx)
        bot.answer_callback_query(call.id, "Removed!" if ok else "Not found")
        try:
            edit_html(chat_id, message_id, _build_history_text(user_id), reply_markup=history_manage_markup(bool(get_user_history(user_id))))
        except Exception:
            send_html(chat_id, _build_history_text(user_id), reply_markup=history_manage_markup(bool(get_user_history(user_id))))
        return

    if call.data == "clear_hist_all":
        clear_history(user_id)
        bot.answer_callback_query(call.id, "All history logs removed!")
        try:
            edit_html(chat_id, message_id, _build_history_text(user_id), reply_markup=history_manage_markup(False))
        except Exception:
            send_html(chat_id, _build_history_text(user_id), reply_markup=history_manage_markup(False))
        return

    if call.data == "check_join":
        if verify_user_membership(user_id):
            bot.answer_callback_query(call.id, "Access Granted! Welcome.")
            try:
                bot.delete_message(chat_id, message_id)
            except Exception:
                pass
            show_main_menu(chat_id, user_name, message_id=None)
        else:
            bot.answer_callback_query(call.id, "Please join the official channel first!", show_alert=True)

    elif call.data == "main_menu":
        user_state[user_id] = None
        bot.answer_callback_query(call.id)
        show_main_menu(chat_id, user_name, message_id=message_id)

    elif call.data == "auto_gaming":
        user_state[user_id] = {"state": "waiting_for_text", "selected_font": "gaming_decor"}
        bot.answer_callback_query(call.id)
        send_html(chat_id, f"{ce(E_GAMING, '')} <b>𝐆𝐚𝐦𝐢𝐧𝐠 𝐏𝐫𝐨 𝐅𝐨𝐧𝐭𝐬 Selected!</b>", reply_markup=return_menu_markup())

    elif call.data == "auto_stylish":
        user_state[user_id] = {"state": "waiting_for_text", "selected_font": "stylish_decor"}
        bot.answer_callback_query(call.id)
        send_html(chat_id, f"{ce(E_RAINBOW, '')} <b>𝐒𝐭𝐲𝐥𝐢𝐬𝐡 𝐀𝐮𝐭𝐨 𝐅𝐨𝐧𝐭𝐬 Selected!</b>", reply_markup=return_menu_markup())

    elif call.data == "my_account":
        bot.answer_callback_query(call.id)
        acc_text = _build_profile_text(call.from_user)
        try:
            edit_html(chat_id, message_id, acc_text, reply_markup=profile_menu_markup())
        except Exception:
            send_html(chat_id, acc_text, reply_markup=profile_menu_markup())

    elif call.data == "saved_fonts":
        bot.answer_callback_query(call.id)
        txt = _build_saved_text(user_id)
        kb = saved_manage_markup(bool(get_user_bookmarks(user_id)))
        try:
            edit_html(chat_id, message_id, txt, reply_markup=kb)
        except Exception:
            send_html(chat_id, txt, reply_markup=kb)

    elif call.data == "history_logs":
        bot.answer_callback_query(call.id)
        txt = _build_history_text(user_id)
        kb = history_manage_markup(bool(get_user_history(user_id)))
        try:
            edit_html(chat_id, message_id, txt, reply_markup=kb)
        except Exception:
            send_html(chat_id, txt, reply_markup=kb)

    elif call.data in FONTS:
        font_name = FONTS[call.data]["name"]
        user_state[user_id] = {"state": "waiting_for_text", "selected_font": call.data}
        bot.answer_callback_query(call.id)
        send_html(
            chat_id,
            f"{ce(E_SPARKLES, '')} <b>𝐒𝐞𝐥𝐞𝐜𝐭𝐞𝐝 𝐒𝐭𝐲𝐥𝐞:</b> {h(font_name)}\n\n"
            f"{ce(E_CHAT, '')} <b>Please enter your text in English here for instant conversion!</b>",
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
        make_btn(contact_owner_btn_text(), style="danger", icon_id=E_CHAT, url=OWNER_CONTACT),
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
        f"{ce(E_LIGHTNING, '')} {brand_text_html()} {ce(E_LIGHTNING, '')}\n"
        f"{bot_title_html()}\n\n"
        f"{ce(E_SPARKLES, '')} 𝐖𝐞𝐥𝐜𝐨𝐦𝐞 𝐁𝐚𝐜𝐤, {h(user_name)}!\n"
        f"{ce(E_DIAMOND, '')} 𝐏𝐫𝐞𝐦𝐢𝐮𝐦 𝐅𝐨𝐧𝐭 𝐆𝐞𝐧𝐞𝐫𝐚𝐭𝐨𝐫 𝐈𝐬 𝐑𝐞𝐚𝐝𝐲.\n\n"
        f"{ce(E_CHECK_OK, '')} 𝐒𝐘𝐒𝐓𝐄𝐌: <b>ONLINE</b>  |  {ce(E_CROWN_VIP, '')} 𝐌𝐎𝐃𝐄: <b>VIP</b>\n\n"
        f"{ce(E_STAR_PURP, '')} 𝐒𝐞𝐥𝐞𝐜𝐭 𝐘𝐨𝐮𝐫 𝐅𝐚𝐯𝐨𝐫𝐢𝐭𝐞 𝐅𝐨𝐧𝐭 𝐒𝐭𝐲𝐥𝐞 {ce(E_PIN, '')}"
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
    kb = types.InlineKeyboardMarkup(row_width=1)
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
    func=lambda m: bool(
        m.from_user
        and m.from_user.id == ADMIN_USER_ID
        and m.reply_to_message
        and isinstance(m.text, str)
        and ("|" in m.text or "btn" in m.text.lower())
    )
)
def process_bcast3_reply(message):
    draft_id, draft = get_pending_draft()
    if not draft:
        return
    markup = _parse_custom_buttons_reply(message.text)
    if not markup:
        send_html(message.chat.id, f'{ce(E_WARN_RED, "")} <b>Invalid format.</b> Use: <code>Btn1: Channel | https://t.me/... | green</code>')
        return
    res = _deliver_to_users(draft["from_chat_id"], draft["message_id"], reply_markup=markup)
    increment_bcast_count()
    delete_pending_draft(draft_id)
    send_html(message.chat.id, _build_bcast_report("Broadcast 3 (Custom)", res))


def _send_70_sections_same_chat(chat_id: int, title: str, sections: list[tuple[str, str, list[str]]], token_id: str):
    total_sections = len(sections)
    for idx, (sec_title, icon, items) in enumerate(sections, start=1):
        lines = "\n".join(f"<code>{_format_num(i)}</code> <code>{h(val)}</code>" for i, val in enumerate(items))
        header = f"{ce(E_FIRE, '')} <b>{h(title)} — {icon} {sec_title}</b> {ce(E_FIRE, '')}\n\n"
        footer = (
            f"\n\n{ce(E_CROWN_TOP, '')} <b>𝐁𝐫𝐚𝐧𝐝𝐞𝐝 𝐁𝐲:</b> {brand_text_html()}"
            if idx == total_sections else ""
        )
        kb = generated_result_markup(token_id) if idx == total_sections else None
        send_html(chat_id, header + lines + footer, reply_markup=kb)


@bot.message_handler(
    func=lambda message: bool(
        message.from_user
        and isinstance(user_state.get(message.from_user.id), dict)
        and user_state.get(message.from_user.id).get("state") in ("deleting_saved_index", "deleting_history_index")
        and isinstance(message.text, str)
    )
)
def handle_delete_index_input(message):
    user_id = message.from_user.id
    state = user_state.get(user_id, {}).get("state")
    raw = (message.text or "").strip().lstrip("#")
    if not raw.isdigit():
        send_html(message.chat.id, f"{ce(E_WARN_RED, '')} <b>Please send a valid number (e.g.</b> <code>1</code><b>).</b>", reply_markup=return_menu_markup())
        return
    idx = int(raw) - 1
    user_state[user_id] = None

    if state == "deleting_saved_index":
        ok = delete_bookmark_at(user_id, idx)
        if ok:
            send_html(message.chat.id, f"{ce(E_CHECK_OK, '')} <b>Saved font #{raw} removed.</b>\n\n" + _build_saved_text(user_id), reply_markup=saved_manage_markup(bool(get_user_bookmarks(user_id))))
        else:
            send_html(message.chat.id, f"{ce(E_CROSS_RED, '')} <b>Invalid item number.</b>", reply_markup=saved_manage_markup(bool(get_user_bookmarks(user_id))))
    else:
        ok = delete_history_at(user_id, idx)
        if ok:
            send_html(message.chat.id, f"{ce(E_CHECK_OK, '')} <b>History #{raw} removed.</b>\n\n" + _build_history_text(user_id), reply_markup=history_manage_markup(bool(get_user_history(user_id))))
        else:
            send_html(message.chat.id, f"{ce(E_CROSS_RED, '')} <b>Invalid item number.</b>", reply_markup=history_manage_markup(bool(get_user_history(user_id))))


@bot.message_handler(
    func=lambda message: bool(
        message.from_user
        and isinstance(user_state.get(message.from_user.id), dict)
        and user_state.get(message.from_user.id).get("state") == "waiting_for_text"
        and isinstance(message.text, str)
    )
)
def generate_font_text(message):
    user_id = message.from_user.id
    user_data = user_state.get(user_id)
    font_key = user_data["selected_font"]
    input_text = message.text

    if font_key in ("gaming_decor", "stylish_decor"):
        if font_key == "gaming_decor":
            font_name = "𝐆𝐚𝐦𝐢𝐧𝐠 𝐏𝐫𝐨 𝐅𝐨𝐧𝐭𝐬"
            sections = build_gaming_decor_sections(input_text)
        else:
            font_name = "𝐒𝐭𝐲𝐥𝐢𝐬𝐡 𝐀𝐮𝐭𝐨 𝐅𝐨𝐧𝐭𝐬"
            sections = build_stylish_decor_sections(input_text)

        first_sample = sections[0][2][0] if sections and sections[0][2] else input_text
        log_activity_enterprise(user_id, f"Generated: {font_name}", first_sample[:35])
        token_id = cache_generated_font(user_id, font_name, first_sample)
        last_generated_font[user_id] = {"font_name": font_name, "converted_text": first_sample}
        _send_70_sections_same_chat(message.chat.id, font_name, sections, token_id)
    else:
        font_name = FONTS[font_key]["name"]
        converted_text = apply_font(input_text, font_key)
        log_activity_enterprise(user_id, f"Generated: {font_name}", converted_text[:35])
        token_id = cache_generated_font(user_id, font_name, converted_text)
        last_generated_font[user_id] = {"font_name": font_name, "converted_text": converted_text}
        response = (
            f"{ce(E_FIRE, '')} <b>𝐆𝐞𝐧𝐞𝐫𝐚𝐭𝐞𝐝 𝐰𝐢𝐭𝐡</b> {h(font_name)} {ce(E_FIRE, '')}\n\n"
            f"<code>{h(converted_text)}</code>\n\n"
            f"{ce(E_CROWN_TOP, '')} <b>𝐁𝐫𝐚𝐧𝐝𝐞𝐝 𝐁𝐲:</b> {brand_text_html()}"
        )
        send_html(message.chat.id, response, reply_markup=generated_result_markup(token_id))

    user_state[user_id] = None


# ==========================================
# 📢 3 BROADCAST CHANNELS HANDLER (PLAIN / FIXED / ASK)
# ==========================================
def _copy_with_markup_fallback(uid: int, from_chat_id: int, message_id: int, reply_markup=None):
    try:
        return bot.copy_message(chat_id=uid, from_chat_id=from_chat_id, message_id=message_id, reply_markup=reply_markup)
    except Exception as ex:
        err = str(ex).lower()
        if reply_markup is not None and ("style" in err or "icon_custom_emoji" in err or "button" in err):
            return bot.copy_message(
                chat_id=uid,
                from_chat_id=from_chat_id,
                message_id=message_id,
                reply_markup=_strip_btn_icons(reply_markup),
            )
        raise


def _deliver_to_users(from_chat_id: int, message_id: int, reply_markup=None):
    users = get_all_registered_users()
    blocked = get_blocked_users()
    delivered = 0
    failed = 0
    for uid in users:
        if uid in blocked:
            continue
        try:
            _copy_with_markup_fallback(uid, from_chat_id, message_id, reply_markup=reply_markup)
            delivered += 1
        except Exception as ex:
            err_s = str(ex).lower()
            if "blocked" in err_s or "forbidden" in err_s or "user is deactivated" in err_s:
                mark_user_blocked(uid)
            else:
                failed += 1
                print(f"Broadcast copy error for {uid}: {ex}")
    return {"total_saved": len(users), "delivered": delivered, "newly_blocked": len(get_blocked_users()), "failed": failed}


def _build_bcast_report(channel_title: str, res: dict) -> str:
    failed_total = int(res.get("failed", 0)) + int(res.get("newly_blocked", 0))
    return (
        f'{ce(E_CROWN_TOP, "")} {bot_title_html()} {ce(E_CROWN_TOP, "")}\n\n'
        f'{ce(E_CHECK_OK, "")} <b>{brand_text_html()} Auto-Broadcast Delivered!</b>\n'
        f'{ce(E_MEGAPHONE, "")} <b>Channel:</b> {h(channel_title)}\n'
        f'{ce(E_PEOPLE, "")} <b>Total Saved Users:</b> <code>{res["total_saved"]}</code>\n'
        f'{ce(E_PLANE, "")} <b>Delivered:</b> <code>{res["delivered"]}</code>\n'
        f'{ce(E_WARN_RED, "")} <b>Blocked/Failed:</b> <code>{failed_total}</code>'
    )


def _is_broadcast_channel(message) -> bool:
    chat = getattr(message, "chat", None)
    if not chat:
        return False
    try:
        cid = int(chat.id)
    except Exception:
        return False
    targets = {
        int(x) for x in (BROADCAST_CHANNEL_PLAIN_ID, BROADCAST_CHANNEL_FIXED_ID, BROADCAST_CHANNEL_ASK_ID) if x
    }
    return cid in targets


@bot.channel_post_handler(func=_is_broadcast_channel)
def broadcast_posts(message):
    try:
        chat_id = int(message.chat.id)
        title = message.chat.title or BOT_NAME
        if chat_id == int(BROADCAST_CHANNEL_PLAIN_ID):
            res = _deliver_to_users(chat_id, message.message_id, reply_markup=None)
            increment_bcast_count()
            if ADMIN_USER_ID:
                send_html(ADMIN_USER_ID, _build_bcast_report(title, res))
        elif chat_id == int(BROADCAST_CHANNEL_FIXED_ID):
            fixed_kb = types.InlineKeyboardMarkup(row_width=1)
            fixed_kb.add(make_btn(contact_owner_btn_text(), style="danger", icon_id=E_CHAT, url=OWNER_CONTACT))
            fixed_kb.add(make_btn("𝐒𝐓𝐀𝐑𝐓 𝐓𝐇𝐄 𝐁𝐎𝐓", style="success", icon_id=E_ROCKET, url=BOT_START_URL))
            res = _deliver_to_users(chat_id, message.message_id, reply_markup=fixed_kb)
            increment_bcast_count()
            if ADMIN_USER_ID:
                send_html(ADMIN_USER_ID, _build_bcast_report(title, res))
        elif chat_id == int(BROADCAST_CHANNEL_ASK_ID) and ADMIN_USER_ID:
            draft_id = f"d{int(message.message_id)}"
            save_pending_draft(draft_id, {"from_chat_id": chat_id, "message_id": int(message.message_id)})
            kb = types.InlineKeyboardMarkup(row_width=1)
            kb.add(make_btn("𝐂𝐀𝐍𝐂𝐄𝐋 𝐃𝐑𝐀𝐅𝐓", style="danger", icon_id=E_CROSS_RED, callback_data=f"bcast3_cancel:{draft_id}"))
            send_html(
                ADMIN_USER_ID,
                f'{ce(E_CROWN_TOP, "")} {bot_title_html()} {ce(E_CROWN_TOP, "")}\n\n'
                f'{ce(E_BELL, "")} <b>{brand_text_html()} Broadcast 3 Pending Draft</b> (<code>{draft_id}</code>)\n'
                f'{ce(E_MEGAPHONE, "")} <b>Channel:</b> {h(title)}\n\n'
                f"Reply with buttons:\n<code>Btn1: Channel | {h(CHANNEL_INVITE_LINK)} | green\nBtn2: Owner | {h(OWNER_CONTACT)} | red</code>",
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
