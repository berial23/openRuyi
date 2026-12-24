# SPDX-License-Identifier: MulanPSL-2.0
"""Portable source inspection and the original 2026-12-03 lexical rules."""
import ctypes
import ctypes.util
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sqlite3
import subprocess
import tarfile
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
import zlib

RULE_VERSION = 'explicit-installation-controls-v2'
SIGNAL = re.compile(r'installed[-_ ]?tests?|install[-_](?:unit[-_])?tests?|tests?[-_]install|install(?:ing)?\s+(?:the\s+)?(?:(?:unit|integration)\s+)?tests?', re.I)
IDENTIFIER = re.compile(r'\b(?:[A-Z0-9_]*INSTALL[A-Z0-9_-]*TEST[A-Z0-9_-]*|[A-Z0-9_-]*TEST[A-Z0-9_-]*INSTALL[A-Z0-9_-]*)\b|file-plug-ins-test|--(?:enable|disable)-ptest', re.I)
CONFIG_NAMES = {'meson.build', 'meson_options.txt', 'meson.options', 'cmakelists.txt',
    'configure.ac', 'configure.in', 'configure', 'makefile', 'gnumakefile', 'makefile.am',
    'makefile.in', 'wscript', 'setup.py', 'setup.cfg', 'pyproject.toml', 'cargo.toml',
    'cargo.toml.orig', 'build.rs', 'makefile.pl', 'build.pl', 'build.zig', 'sconstruct',
    'sconscript', 'jamroot', 'jamfile', 'build', 'build.bazel', 'justfile', 'kconfig',
    'pom.xml', 'build.xml', 'package.json', 'global.json', 'moz.build', 'moz.configure',
    'meson_options.txt.in', 'meson.options.in'}
CONFIG_SUFFIXES = ('.cmake', '.cmake.in', '.m4', '.mk', '.am', '.ac', '.bzl', '.gni',
    '.gn', '.gyp', '.gypi', '.pro', '.pri', '.props', '.targets', '.csproj', '.fsproj',
    '.vbproj', '.gradle', '.gradle.kts', '.configure')
ARCHIVE = re.compile(r'\.(?:tar(?:\.(?:gz|bz2|xz|zst|zstd|lz|lzma))?|tgz|tbz2?|txz|zip|crate|obscpio)(?:$|[#?])|/download(?:$|[#?])', re.I)


def json_save(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + '.tmp')
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    temporary.replace(path)


def file_sha256(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def analyze(data, member):
    """Return signals, not automatic semantic acceptance decisions."""
    if b'\0' in data:
        return []
    lines = data.decode('utf-8', errors='replace').splitlines()
    hits = []
    for i, line in enumerate(lines):
        lower = line.lower()
        # A necessary condition of the original expressions; avoids costly
        # regex work on unrelated generated build files without changing hits.
        if line.isascii() and not (('install' in lower and 'test' in lower) or 'file-plug-ins-test' in lower or 'ptest' in lower):
            continue
        if SIGNAL.search(line) or IDENTIFIER.search(line):
            hits.append({'path': member, 'line': i + 1, 'text': line.strip()[:1200],
                'identifiers': sorted(set(IDENTIFIER.findall(line))),
                'context': '\n'.join(lines[max(0, i-2):i+5])})
    return hits


def is_configuration(name):
    base = PurePosixPath(name).name.lower()
    return base in CONFIG_NAMES or base.endswith(CONFIG_SUFFIXES) or base.startswith(
        ('makefile', 'gnumakefile', 'wscript', 'cmakelists.txt'))


def safe_member(name):
    p = PurePosixPath(name.replace('\\', '/'))
    return not p.is_absolute() and '..' not in p.parts and not re.match(r'^[A-Za-z]:', name)


def read_archive(path):
    """Yield selected regular files; never extract or run archive members."""
    path = Path(path)
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as archive:
            for item in archive.infolist():
                mode = item.external_attr >> 16
                if (not item.is_dir() and mode & 0o170000 != 0o120000 and
                        safe_member(item.filename) and is_configuration(item.filename)):
                    yield item.filename, archive.read(item)
        return
    with path.open('rb') as stream:
        magic = stream.read(8)
    if magic.startswith((b'070701', b'070702')):
        with path.open('rb') as stream:
            while True:
                header = stream.read(110)
                if not header:
                    raise ValueError('Truncated cpio archive: no trailer')
                if len(header) != 110 or header[:6] not in (b'070701', b'070702'):
                    raise ValueError('Invalid cpio header')
                values = [int(header[6+i*8:14+i*8], 16) for i in range(13)]
                mode, size, namesize = values[1], values[6], values[11]
                encoded = stream.read(namesize)
                if len(encoded) != namesize:
                    raise ValueError('Truncated cpio member name')
                name = encoded.rstrip(b'\0').decode(errors='replace')
                stream.read((-110-namesize) % 4)
                if name == 'TRAILER!!!':
                    return
                wanted = mode & 0o170000 == 0o100000 and safe_member(name) and is_configuration(name)
                if wanted:
                    data = stream.read(size)
                    if len(data) != size:
                        raise ValueError('Truncated cpio payload')
                    yield name, data
                else:
                    if stream.seek(size, 1) > path.stat().st_size:
                        raise ValueError('Truncated cpio payload')
                stream.read((-size) % 4)
    try:
        archive = tarfile.open(path, 'r|*')
    except tarfile.ReadError:
        yield from read_libarchive(path)
        return
    with archive:
        for item in archive:
            if item.isfile() and safe_member(item.name) and is_configuration(item.name):
                yield item.name, archive.extractfile(item).read()


def read_libarchive(path):
    """Optional system libarchive supports lzip/zstd without platform paths."""
    name = ctypes.util.find_library('archive')
    if not name:
        raise ValueError('Unsupported archive format; install system libarchive (or use a Python with support for this compression)')
    lib = ctypes.CDLL(name)
    ptr = ctypes.c_void_p
    lib.archive_read_new.restype = ptr
    for fun in ['archive_read_support_filter_all', 'archive_read_support_format_all',
                'archive_read_free', 'archive_read_data_skip']:
        getattr(lib, fun).argtypes = [ptr]
        getattr(lib, fun).restype = ctypes.c_int
    lib.archive_read_open_filename.argtypes = [ptr, ctypes.c_char_p, ctypes.c_size_t]
    lib.archive_read_open_filename.restype = ctypes.c_int
    lib.archive_read_next_header.argtypes = [ptr, ctypes.POINTER(ptr)]
    lib.archive_read_next_header.restype = ctypes.c_int
    lib.archive_entry_pathname.argtypes = [ptr]
    lib.archive_entry_pathname.restype = ctypes.c_char_p
    lib.archive_entry_filetype.argtypes = [ptr]
    lib.archive_entry_filetype.restype = ctypes.c_uint
    lib.archive_read_data.argtypes = [ptr, ptr, ctypes.c_size_t]
    lib.archive_read_data.restype = ctypes.c_longlong
    lib.archive_error_string.argtypes = [ptr]
    lib.archive_error_string.restype = ctypes.c_char_p
    handle = lib.archive_read_new()
    def error():
        return (lib.archive_error_string(handle) or b'libarchive read error').decode(errors='replace')
    try:
        lib.archive_read_support_filter_all(handle)
        lib.archive_read_support_format_all(handle)
        if lib.archive_read_open_filename(handle, str(path).encode(), 65536) < 0:
            raise ValueError(error())
        entry = ptr()
        while True:
            code = lib.archive_read_next_header(handle, ctypes.byref(entry))
            if code == 1:
                break
            if code < 0:
                raise ValueError(error())
            member = lib.archive_entry_pathname(entry).decode(errors='replace')
            if lib.archive_entry_filetype(entry) != 0o100000 or not safe_member(member) or not is_configuration(member):
                lib.archive_read_data_skip(handle)
                continue
            blocks = []
            buffer = ctypes.create_string_buffer(1024 * 1024)
            while True:
                length = lib.archive_read_data(handle, buffer, len(buffer))
                if length < 0:
                    raise ValueError(error())
                if not length:
                    break
                blocks.append(buffer.raw[:length])
            yield member, b''.join(blocks)
    finally:
        lib.archive_read_free(handle)


def expand(value, macros):
    """Static expansion only: never evaluate RPM Lua, shell, or source code."""
    for _ in range(30):
        updated = re.sub(r'%\{\?(\w+):([^{}]*)\}', lambda m: m[2] if m[1] in macros else '', value)
        updated = re.sub(r'%\{!\?(\w+):([^{}]*)\}', lambda m: '' if m[1] in macros else m[2], updated)
        updated = re.sub(r'%\{\?(\w+)\}', lambda m: macros.get(m[1], ''), updated)
        updated = re.sub(r'%\{(\w+)\}', lambda m: macros.get(m[1], m[0]), updated)
        updated = re.sub(r'%(name|version|url)\b', lambda m: macros.get(m[1], m[0]), updated)
        if updated == value:
            return updated
        value = updated
    return value


def parse_spec(data, relative):
    name = PurePosixPath(relative).stem
    text = data.decode('utf-8', errors='replace')
    macros = {'name': name, 'nil': ''}
    for line in text.splitlines():
        m = re.match(r'^%(?:global|define)\s+(\w+)\s+(.+)$', line)
        if m and '%(' not in m[2] and '%{lua:' not in m[2]:
            macros[m[1]] = m[2]
        m = re.match(r'^(Version|URL):\s*(.+)$', line, re.I)
        if m:
            macros.setdefault(m[1].lower(), m[2])
    sources, expected, vcs = [], None, None
    for number, line in enumerate(text.splitlines(), 1):
        m = re.match(r'^#!RemoteAsset:\s*sha256:([a-f0-9]{64})', line)
        if m:
            expected = m[1]
        m = re.match(r'^#!RemoteAsset:\s*git\+(\S+)', line)
        if m:
            vcs = expand(m[1], macros)
        m = re.match(r'^Source(\d*):\s*(\S+)', line)
        if m:
            sources.append({'number': int(m[1] or 0), 'url': expand(m[2], macros),
                'sha256': expected, 'spec_line': number, 'vcs_source': vcs})
            expected, vcs = None, None
    system = re.search(r'^BuildSystem:\s*(\S+)', text, re.M)
    return {'package': name, 'version': expand(macros.get('version', ''), macros),
        'spec_path': relative, 'spec_sha256': hashlib.sha256(data).hexdigest(),
        'build_system': system[1] if system else 'custom', 'sources': sources}


def inventory(repo):
    repo = Path(repo).resolve()
    specs = repo / 'SPECS'
    if not specs.is_dir():
        raise ValueError('--repo must contain SPECS/<package>/<package>.spec')
    result = subprocess.run(['git', '-C', str(repo), 'rev-parse', 'HEAD'], capture_output=True, text=True)
    commit = result.stdout.strip() if result.returncode == 0 else None
    rows = [parse_spec(p.read_bytes(), p.relative_to(repo).as_posix()) for p in sorted(specs.glob('*/*.spec'))]
    return {'repository': 'local-checkout', 'commit': commit,
        'input_identity': 'actual working-tree SPEC hashes (uncommitted changes included)', 'packages': rows}


def source_urls(source):
    url, vcs = source['url'], source.get('vcs_source')
    if not url.startswith(('https://', 'http://')) and vcs:
        parsed = urllib.parse.urlsplit(vcs)
        ref = parsed.fragment
        base = urllib.parse.urlunsplit(parsed._replace(fragment='')).removesuffix('.git').rstrip('/')
        if parsed.hostname == 'github.com':
            url = 'https://codeload.github.com/' + urllib.parse.urlsplit(base).path.strip('/') + '/tar.gz/' + urllib.parse.quote(ref, safe='/')
        elif 'gitlab' in (parsed.hostname or ''):
            url = base + '/-/archive/' + urllib.parse.quote(ref, safe='/') + '/' + base.rsplit('/', 1)[-1] + '-' + urllib.parse.quote(ref, safe='') + '.tar.gz'
        elif 'googlesource.com' in (parsed.hostname or ''):
            url = base + '/+archive/' + urllib.parse.quote(ref, safe='/') + '.tar.gz'
        elif 'savannah.gnu.org' in (parsed.hostname or ''):
            url = 'https://cgit.git.savannah.gnu.org/cgit/gnulib.git/snapshot/gnulib-' + urllib.parse.quote(ref, safe='') + '.tar.gz'
    if not url.startswith(('https://', 'http://')) or '%{' in url or '%(' in url or re.search(r'%(?:name|version|url)\b', url):
        return []
    parsed = urllib.parse.urlsplit(url)
    if parsed.username or parsed.password:
        raise ValueError('Embedded URL credentials are not supported')
    url = urllib.parse.urlunsplit(parsed._replace(fragment='')).replace('http://', 'https://', 1)
    mirrors = []
    if parsed.hostname == 'ftpmirror.gnu.org':
        mirrors.append('https://ftp.gnu.org/gnu/' + parsed.path.removeprefix('/gnu/').lstrip('/'))
    if parsed.hostname == 'invisible-mirror.net':
        mirrors.append(url.replace('invisible-mirror.net', 'invisible-island.net'))
    if parsed.hostname == 'downloads.xiph.org':
        mirrors.append(url.replace('https://downloads.xiph.org/', 'https://ftp.fau.de/xiph/'))
    return list(dict.fromkeys(mirrors + [url]))


def http_read(url, timeout):
    request = urllib.request.Request(url, headers={'User-Agent': 'openruyi-installed-tests-static-scan/1'})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read()


def public_cache_locations(package, source, base, timeout, directory_cache):
    if package not in directory_cache:
        url = base.rstrip('/') + '/' + urllib.parse.quote(package, safe='') + '?expand=1'
        directory_cache[package] = ET.fromstring(http_read(url, timeout))
    root = directory_cache[package]
    parsed = urllib.parse.urlsplit(source['url'])
    filename = PurePosixPath(parsed.fragment.lstrip('/') or parsed.path).name
    entries = [e for e in root.findall('entry') if e.get('name') == filename or e.get('name', '').endswith(':' + filename)]
    if not entries and source.get('vcs_source'):
        entries = [e for e in root.findall('entry') if e.get('name', '').endswith('.obscpio')]
    return [{'url': base.rstrip('/') + '/' + urllib.parse.quote(package, safe='') + '/' +
        urllib.parse.quote(e.get('name'), safe='') + '?rev=' + root.get('srcmd5'),
        'md5': e.get('md5'), 'source_revision': root.get('srcmd5')} for e in entries]


def acquire(package, source, cache, cache_url, offline, timeout, max_bytes):
    """Content identity is checked before any archive is accepted."""
    cache = Path(cache)
    directory = cache / package
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / ('Source' + str(source['number']) + '.archive')
    receipt = target.with_suffix('.json')
    expected = source.get('sha256')
    if target.is_file():
        previous = json.loads(receipt.read_text()) if receipt.is_file() else {}
        known = expected or (previous.get('sha256') if previous.get('source') == source else None)
        actual = file_sha256(target)
        if known and actual == known:
            return target, {'source_sha256': actual, 'integrity': 'SPEC-SHA256' if expected else 'previous-acquisition-receipt', 'acquisition': 'verified-cache'}
    if offline:
        raise ValueError('Offline cache missing or source hash not verified')
    attempts, locations = [], []
    if cache_url:
        try:
            locations.extend(public_cache_locations(package, source, cache_url, timeout, {}))
        except Exception as error:
            attempts.append({'operation': 'public-source-directory', 'error': str(error)})
    locations.extend({'url': url} for url in source_urls(source))
    for location in locations:
        temporary = target.with_name(target.name + '.part')
        try:
            request = urllib.request.Request(location['url'], headers={'User-Agent': 'openruyi-installed-tests-static-scan/1'})
            count, sha, md5 = 0, hashlib.sha256(), hashlib.md5()
            with urllib.request.urlopen(request, timeout=timeout) as response, temporary.open('wb') as output:
                for block in iter(lambda: response.read(1024 * 1024), b''):
                    count += len(block)
                    if max_bytes and count > max_bytes:
                        raise ValueError('Configured download size limit exceeded; source remains unresolved')
                    sha.update(block)
                    md5.update(block)
                    output.write(block)
            if expected and sha.hexdigest() != expected:
                raise ValueError('SHA256 differs from unchanged SPEC')
            if location.get('md5') and md5.hexdigest() != location['md5']:
                raise ValueError('MD5 differs from immutable public source-directory receipt')
            with temporary.open('rb') as stream:
                if stream.read(512).lstrip().lower().startswith((b'<!doctype html', b'<html')):
                    raise ValueError('HTML response is not a source archive')
            temporary.replace(target)
            info = {'source': source, 'sha256': sha.hexdigest(), 'location': location,
                'integrity': 'SPEC-SHA256' if expected else 'public-cache-MD5' if location.get('md5') else 'direct-source-no-SPEC-checksum'}
            json_save(receipt, info)
            return target, {'source_sha256': sha.hexdigest(), 'integrity': info['integrity'],
                'acquisition': 'downloaded', 'location': location, 'attempts': attempts}
        except Exception as error:
            attempts.append({'url': location['url'], 'error': str(error)})
        finally:
            temporary.unlink(missing_ok=True)
    raise ValueError(json.dumps({'source_acquisition_failed': attempts}, ensure_ascii=False))


class Snapshot:
    """Read-only, compressed and content-addressed source-configuration corpus."""
    def __init__(self, path):
        from .storage import restore_snapshot
        restore_snapshot(path)
        self.path = Path(path).resolve()
        self.db = sqlite3.connect(self.path.as_uri() + '?mode=ro', uri=True)
        self.db.execute('PRAGMA query_only=ON')

    def metadata(self):
        return {key: json.loads(value) for key, value in self.db.execute('SELECT key,value FROM meta')}

    def packages(self):
        for name, value in self.db.execute('SELECT name,record FROM packages ORDER BY name'):
            yield name, json.loads(value)

    def files(self, package):
        yield from self.db.execute('SELECT source_no,path,sha256,kind FROM files WHERE package=? ORDER BY source_no,path', (package,))

    def blob(self, sha):
        row = self.db.execute('SELECT compressed FROM blobs WHERE sha256=?', (sha,)).fetchone()
        if row is None:
            raise ValueError('Missing snapshot blob: ' + sha)
        try:
            data = zlib.decompress(row[0])
        except zlib.error as error:
            raise ValueError('Corrupt snapshot blob: ' + sha) from error
        if hashlib.sha256(data).hexdigest() != sha:
            raise ValueError('Snapshot blob checksum mismatch: ' + sha)
        return data

    def close(self):
        self.db.close()
