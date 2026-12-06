"""مولّد تلقائياً — مكتبة mysql_mcp_server لـ APL.

مكتبة mysql_mcp_server للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mysql_mcp_server، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MYSQL_MCP_SERVER_FUNCS = {
    "ميسقل_مكب_سيرفير_سيرفير_استدعاء_تول": "mysql_mcp_server.server.call_tool",
    "ميسقل_مكب_سيرفير_سيرفير_اقرأ_ريساورك": "mysql_mcp_server.server.read_resource",
    "ميسقل_مكب_سيرفير_سيرفير_بارس_تابل_ارج": "mysql_mcp_server.server.parse_table_arg",
    "ميسقل_مكب_سيرفير_سيرفير_جلب_برومبت": "mysql_mcp_server.server.get_prompt",
    "ميسقل_مكب_سيرفير_سيرفير_جلب_دب_إعداد": "mysql_mcp_server.server.get_db_config",
    "ميسقل_مكب_سيرفير_سيرفير_شغّل_كويري": "mysql_mcp_server.server.run_query",
    "ميسقل_مكب_سيرفير_سيرفير_فاليدات_يدينتيفير": "mysql_mcp_server.server.validate_identifier",
    "ميسقل_مكب_سيرفير_سيرفير_قائمة_برومبتس": "mysql_mcp_server.server.list_prompts",
    "ميسقل_مكب_سيرفير_سيرفير_قائمة_تولس": "mysql_mcp_server.server.list_tools",
    "ميسقل_مكب_سيرفير_سيرفير_قائمة_ريساورسيس": "mysql_mcp_server.server.list_resources",
    "ميسقل_مكب_سيرفير_سيرفير_قائمة_ريساورك_تيمبلاتيس": "mysql_mcp_server.server.list_resource_templates",
    "ميسقل_مكب_سيرفير_سيرفير_ميب_سش_تونيل": "mysql_mcp_server.server.maybe_ssh_tunnel",
    "ميسقل_مكب_سيرفير_سيرفير_مين": "mysql_mcp_server.server.main",
    "ميسقل_مكب_سيرفير_مين": "mysql_mcp_server.main",
}

MYSQL_MCP_SERVER_CONSTS = {
}

IMPORT_MODULES = ['mysql_mcp_server', 'mysql_mcp_server.server']
IMPORT_CHECK = r"(?<![\w.])(?:mysql_mcp_server)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MYSQL_MCP_SERVER_HELP = [
    "# mysql_mcp_server - مكتبة mysql_mcp_server للغة APL",
]

_MYSQL_MCP_SERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mysql_mcp_server_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MYSQL_MCP_SERVER_CONSTS:
        return MYSQL_MCP_SERVER_CONSTS[word]
    if word in MYSQL_MCP_SERVER_FUNCS:
        return MYSQL_MCP_SERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MYSQL_MCP_SERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MYSQL_MCP_SERVER_TOKEN.sub(_mysql_mcp_server_replace, text)
