# pypurs: raw
import os
import posixpath


def normalize(p):
    if p == "":
        return "."
    trailing = p.endswith(os.sep) and len(p) > 1
    out = os.path.normpath(p)
    if trailing and not out.endswith(os.sep):
        out += os.sep
    return out


def concat(segments):
    non_empty = [s for s in segments if s]
    if not non_empty:
        return "."
    return normalize(os.sep.join(non_empty))


def resolve(from_paths):
    def _g(to_path):
        def _eff():
            parts = [*from_paths, to_path]
            cur = os.getcwd()
            for p in parts:
                if not p:
                    continue
                cur = os.path.join(cur, p)
            return os.path.normpath(cur)

        return _eff

    return _g


def relative(from_p):
    def _g(to_p):
        f = os.path.abspath(from_p)
        t = os.path.abspath(to_p)
        if f == t:
            return ""
        return os.path.relpath(t, f)

    return _g


def dirname(p):
    if not p:
        return "."
    d = os.path.dirname(p.rstrip(os.sep) or os.sep)
    return d if d else "."


def basename(p):
    return os.path.basename(p.rstrip(os.sep)) if p != os.sep else ""


def basenameWithoutExt(p):
    def _g(ext):
        b = basename(p)
        if ext and b.endswith(ext):
            return b[: -len(ext)]
        return b

    return _g


def extname(p):
    b = basename(p)
    if b in ("", ".", ".."):
        return ""
    _, ext = posixpath.splitext(b)
    return ext


sep = os.sep
delimiter = os.pathsep


def parse(p):
    root = os.sep if p.startswith(os.sep) else ""
    d = os.path.dirname(p.rstrip(os.sep) if len(p) > 1 else p)
    b = basename(p)
    ext = extname(p)
    name = b[: -len(ext)] if ext else b
    return {"root": root, "dir": d, "base": b, "ext": ext, "name": name}


def isAbsolute(p):
    return os.path.isabs(p)
