import os
import glob


def _user_home():
    """Return the invoking user's home directory.

    On POSIX with sudo, this returns the invoking user's home (~user), not
    /root, so ~/.vscode-server and ~/.gemini are resolved correctly."""
    if os.name == "posix":
        from patcher.utils.file import get_posix_invoking_user_home
        home = get_posix_invoking_user_home()
        if home:
            return home
    return os.path.expanduser("~")


def clean_path(raw_path):
    """Remove surrounding whitespace and quotes consistently with IDE and agy discovery."""
    return raw_path.strip().strip('"').strip("'")


def _extension_roots():
    """Return VS Code extension roots (standard, Insiders, OSS, remote-server).

    VSCODE_EXTENSIONS takes priority when it is set and points to a directory."""
    home = _user_home()
    roots = []
    env = os.environ.get("VSCODE_EXTENSIONS")
    if env and os.path.isdir(env):
        roots.append(env)
    roots += [
        os.path.join(home, ".vscode", "extensions"),
        os.path.join(home, ".vscode-insiders", "extensions"),
        os.path.join(home, ".vscode-oss", "extensions"),
        os.path.join(home, ".vscode-server", "extensions"),
        os.path.join(home, ".vscode-server-insiders", "extensions"),
    ]
    seen = set()
    out = []
    for r in roots:
        key = os.path.normcase(os.path.abspath(r))
        if key not in seen and os.path.isdir(r):
            seen.add(key)
            out.append(r)
    return out


def find_extension_dir():
    """Return the newest google.google-antigravity-* extension directory.

    Directory names include versions, so match the pattern and sort by mtime,
    newest first."""
    candidates = []
    for root in _extension_roots():
        candidates += glob.glob(
            os.path.join(root, "google.google-antigravity-*")
        )
    dirs = [d for d in candidates if os.path.isdir(d)]
    if not dirs:
        return ""
    dirs.sort(key=lambda d: os.path.getmtime(d), reverse=True)
    return dirs[0]


def find_extension_js():
    """Return the google.google-antigravity extension.js path or an empty string."""
    ext_dir = find_extension_dir()
    if not ext_dir:
        return ""
    js = os.path.join(ext_dir, "extension.js")
    return js if os.path.isfile(js) else ""


def resolve_extension_path(raw_path):
    """Resolve a user-provided extension.js path.

    Accepts the extension.js file itself, a google.google-antigravity-* directory,
    or the root extensions directory."""
    if not raw_path:
        return ""
    cleaned = clean_path(raw_path)
    if not cleaned:
        return ""
    resolved = os.path.abspath(os.path.expandvars(os.path.expanduser(cleaned)))

    if os.path.isfile(resolved):
        if os.path.basename(resolved).lower() == "extension.js":
            return resolved
        return resolved

    if os.path.isdir(resolved):
        direct = os.path.join(resolved, "extension.js")
        if os.path.isfile(direct):
            return direct
        hits = glob.glob(
            os.path.join(resolved, "google.google-antigravity-*", "extension.js")
        )
        hits = [h for h in hits if os.path.isfile(h)]
        if hits:
            hits.sort(key=lambda p: os.path.getmtime(p), reverse=True)
            return hits[0]

    return ""


def find_gemini_antigravity_binary():
    """Find the binary downloaded by the extension into ~/.gemini/bin.

    Windows: antigravity.exe / agy.exe. macOS/Linux: antigravity / agy.
    Returns a path or an empty string and is used only by the VS Code patch flow."""
    home = _user_home()
    ext = ".exe" if os.name == "nt" else ""
    for name in ("antigravity", "agy"):
        p = os.path.join(home, ".gemini", "bin", name + ext)
        if os.path.isfile(p):
            return p
    return ""


def describe_gemini_binary_path():
    """Return the human-readable expected binary path for messages."""
    name = "antigravity.exe" if os.name == "nt" else "antigravity"
    return os.path.join("~", ".gemini", "bin", name)
