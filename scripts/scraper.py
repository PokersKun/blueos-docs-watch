#!/usr/bin/env python3
"""
BlueOS Documentation Scraper
Fetches documentation from developers-watch.vivo.com.cn and studio.blueos.com.cn,
converts HTML content to Markdown, and saves with proper directory structure.
"""

import os
import re
import sys
import time
import urllib.request
import urllib.error
from html.parser import HTMLParser
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

WATCH_BASE = "https://developers-watch.vivo.com.cn"
STUDIO_BASE = "https://studio.blueos.com.cn"

# ============================================================
# HTML to Markdown Converter
# ============================================================

class HTML2Markdown(HTMLParser):
    """Converts HTML to Markdown, handling common doc elements."""

    BLOCK_TAGS = {'div', 'p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
                  'ul', 'ol', 'li', 'table', 'thead', 'tbody', 'tr', 'th', 'td',
                  'pre', 'blockquote', 'br', 'hr', 'figure', 'figcaption',
                  'section', 'article', 'header', 'footer', 'nav', 'aside',
                  'details', 'summary', 'dl', 'dt', 'dd'}

    def __init__(self):
        super().__init__()
        self.output = []
        self.tag_stack = []
        self.in_pre = False
        self.pre_content = []
        self.in_code = False
        self.code_lang = ""
        self.in_table = False
        self.table_rows = []
        self.current_row = []
        self.current_cell = []
        self.in_cell = False
        self.cell_tag = ""
        self.list_stack = []  # stack of ('ul'/'ol', counter)
        self.in_li = False
        self.li_content = []
        self.in_a = False
        self.a_href = ""
        self.a_text = []
        self.in_heading = False
        self.heading_level = 0
        self.heading_text = []
        self.skip_tag = False
        self.skip_depth = 0
        self.in_blockquote = False
        self.bq_content = []
        self.in_details = False
        self.in_summary = False
        self.summary_text = []
        self.details_content = []

    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)

        # Skip void elements that we don't need
        if tag in ('link',):
            return

        # Skip SVG, script, style, nav elements
        if tag in ('svg', 'script', 'style', 'nav', 'button'):
            self.skip_tag = True
            self.skip_depth = 1
            return

        if self.skip_tag:
            self.skip_depth += 1
            return

        # Skip anchor permalinks
        if tag == 'a' and attrs_dict.get('class', '') == 'anchor before':
            self.skip_tag = True
            self.skip_depth = 1
            return

        self.tag_stack.append(tag)

        if tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            self.in_heading = True
            self.heading_level = int(tag[1])
            self.heading_text = []

        elif tag == 'p':
            if not self.in_li and not self.in_cell and not self.in_blockquote:
                pass  # Will add newline on close

        elif tag == 'br':
            if self.in_li:
                self.li_content.append('  \n')
            elif self.in_cell:
                self.current_cell.append('<br>')
            elif self.in_heading:
                self.heading_text.append(' ')
            elif self.in_blockquote:
                self.bq_content.append('\n')
            else:
                self.output.append('  \n')

        elif tag == 'hr':
            self.output.append('\n---\n\n')

        elif tag == 'strong' or tag == 'b':
            self._append_inline('**')

        elif tag == 'em' or tag == 'i':
            self._append_inline('*')

        elif tag == 'del' or tag == 's':
            self._append_inline('~~')

        elif tag == 'code':
            if not self.in_pre:
                self.in_code = True
                self._append_inline('`')

        elif tag == 'pre':
            self.in_pre = True
            self.pre_content = []
            self.output.append('\n')

        elif tag == 'a':
            href = attrs_dict.get('href', '')
            if href and not href.startswith('#') and not href.startswith('javascript:'):
                self.in_a = True
                self.a_href = href
                self.a_text = []

        elif tag == 'img':
            src = attrs_dict.get('src', '')
            alt = attrs_dict.get('alt', '')
            if src:
                if src.startswith('/'):
                    # Make absolute
                    src = WATCH_BASE + src
                img_md = f'![{alt}]({src})'
                if self.in_li:
                    self.li_content.append(img_md)
                elif self.in_cell:
                    self.current_cell.append(img_md)
                else:
                    self.output.append(img_md)

        elif tag == 'ul':
            self.list_stack.append(('ul', 0))

        elif tag == 'ol':
            start = int(attrs_dict.get('start', '1'))
            self.list_stack.append(('ol', start - 1))

        elif tag == 'li':
            self.in_li = True
            self.li_content = []

        elif tag == 'table':
            self.in_table = True
            self.table_rows = []

        elif tag == 'thead' or tag == 'tbody':
            pass

        elif tag == 'tr':
            self.current_row = []

        elif tag in ('th', 'td'):
            self.in_cell = True
            self.cell_tag = tag
            self.current_cell = []

        elif tag == 'blockquote':
            self.in_blockquote = True
            self.bq_content = []

        elif tag == 'details':
            self.in_details = True
            self.details_content = []

        elif tag == 'summary':
            self.in_summary = True
            self.summary_text = []

        elif tag == 'span':
            cls = attrs_dict.get('class', '')
            if 'gatsby-highlight' in cls or 'language-' in cls:
                # Extract language from class
                lang_match = re.search(r'language-(\w+)', cls)
                if lang_match:
                    self.code_lang = lang_match.group(1)

        elif tag == 'div':
            cls = attrs_dict.get('class', '')
            if 'gatsby-highlight' in cls:
                lang_match = re.search(r'language-(\w+)', cls)
                if lang_match:
                    self.code_lang = lang_match.group(1)
            elif 'ec-line' in cls and self.in_pre:
                # Expressive code line marker - add newline between lines
                if self.pre_content and self.pre_content[-1] != '\n':
                    self.pre_content.append('\n')

        elif tag == 'figure':
            cls = attrs_dict.get('class', '')
            if 'frame' in cls:
                pass  # Will be handled by pre inside

        elif tag == 'figcaption':
            pass  # Skip figcaptions (usually just UI chrome)

    def handle_endtag(self, tag):
        if self.skip_tag:
            self.skip_depth -= 1
            if self.skip_depth <= 0:
                self.skip_tag = False
                self.skip_depth = 0
            return

        if tag in self.tag_stack:
            # Pop up to this tag
            while self.tag_stack and self.tag_stack[-1] != tag:
                self.tag_stack.pop()
            if self.tag_stack:
                self.tag_stack.pop()

        if tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            text = ''.join(self.heading_text).strip()
            if text:
                prefix = '#' * self.heading_level
                self.output.append(f'\n{prefix} {text}\n\n')
            self.in_heading = False
            self.heading_level = 0

        elif tag == 'p':
            if self.in_li:
                self.li_content.append('\n')
            elif self.in_cell:
                self.current_cell.append(' ')
            elif self.in_blockquote:
                self.bq_content.append('\n\n')
            elif self.in_details and not self.in_summary:
                self.details_content.append('\n\n')
            else:
                self.output.append('\n\n')

        elif tag == 'strong' or tag == 'b':
            self._append_inline('**')

        elif tag == 'em' or tag == 'i':
            self._append_inline('*')

        elif tag == 'del' or tag == 's':
            self._append_inline('~~')

        elif tag == 'code':
            if not self.in_pre:
                self.in_code = False
                self._append_inline('`')

        elif tag == 'pre':
            self.in_pre = False
            lang = self.code_lang or ""
            self.code_lang = ""
            # Flush collected pre content as a fenced code block
            code_text = ''.join(self.pre_content)
            # Clean up: remove extra blank lines but keep structure
            code_text = code_text.strip('\n')
            if code_text:
                self.output.append(f'```{lang}\n{code_text}\n```\n\n')
            self.pre_content = []

        elif tag == 'a':
            if self.in_a:
                text = ''.join(self.a_text).strip()
                if text:
                    link_md = f'[{text}]({self.a_href})'
                    if self.in_li:
                        self.li_content.append(link_md)
                    elif self.in_cell:
                        self.current_cell.append(link_md)
                    elif self.in_heading:
                        self.heading_text.append(text)
                    elif self.in_blockquote:
                        self.bq_content.append(link_md)
                    else:
                        self.output.append(link_md)
                self.in_a = False
                self.a_href = ""

        elif tag == 'li':
            if self.list_stack:
                list_type, counter = self.list_stack[-1]
                indent = '  ' * (len(self.list_stack) - 1)
                content = ''.join(self.li_content).strip()
                if list_type == 'ul':
                    self.output.append(f'{indent}- {content}\n')
                else:
                    counter += 1
                    self.list_stack[-1] = (list_type, counter)
                    self.output.append(f'{indent}{counter}. {content}\n')
            self.in_li = False
            self.li_content = []

        elif tag == 'ul' or tag == 'ol':
            if self.list_stack:
                self.list_stack.pop()
            if not self.list_stack:
                self.output.append('\n')

        elif tag in ('th', 'td'):
            self.in_cell = False
            cell_text = ''.join(self.current_cell).strip().replace('\n', '<br>')
            self.current_row.append((self.cell_tag, cell_text))
            self.current_cell = []

        elif tag == 'tr':
            if self.current_row:
                self.table_rows.append(list(self.current_row))
            self.current_row = []

        elif tag == 'table':
            self._flush_table()
            self.in_table = False

        elif tag == 'blockquote':
            content = ''.join(self.bq_content).strip()
            if content:
                lines = content.split('\n')
                quoted = '\n'.join(f'> {line}' for line in lines)
                self.output.append(f'\n{quoted}\n\n')
            self.in_blockquote = False

        elif tag == 'summary':
            text = ''.join(self.summary_text).strip()
            if text:
                self.details_content.append(f'**{text}**\n\n')
            self.in_summary = False

        elif tag == 'details':
            content = ''.join(self.details_content).strip()
            if content:
                self.output.append(f'\n{content}\n\n')
            self.in_details = False

    def handle_data(self, data):
        if self.skip_tag:
            return

        if self.in_pre:
            # Collect pre content - will be flushed on </pre>
            self.pre_content.append(data)
            return

        text = data
        if not self.in_code:
            # Collapse whitespace for non-code content
            text = re.sub(r'\s+', ' ', text)

        if self.in_a:
            self.a_text.append(text)
        elif self.in_heading:
            self.heading_text.append(text)
        elif self.in_li:
            self.li_content.append(text)
        elif self.in_cell:
            self.current_cell.append(text)
        elif self.in_blockquote:
            self.bq_content.append(text)
        elif self.in_summary:
            self.summary_text.append(text)
        elif self.in_details and not self.in_summary:
            self.details_content.append(text)
        else:
            self.output.append(text)

    def handle_entityref(self, name):
        entities = {'amp': '&', 'lt': '<', 'gt': '>', 'quot': '"', 'apos': "'",
                    'nbsp': ' ', 'mdash': '\u2014', 'ndash': '\u2013',
                    'laquo': '\u00ab', 'raquo': '\u00bb'}
        char = entities.get(name, f'&{name};')
        self.handle_data(char)

    def handle_charref(self, name):
        try:
            if name.startswith('x'):
                char = chr(int(name[1:], 16))
            else:
                char = chr(int(name))
            self.handle_data(char)
        except (ValueError, OverflowError):
            self.handle_data(f'&#{name};')

    def _append_inline(self, marker):
        if self.in_a:
            self.a_text.append(marker)
        elif self.in_heading:
            self.heading_text.append(marker)
        elif self.in_li:
            self.li_content.append(marker)
        elif self.in_cell:
            self.current_cell.append(marker)
        elif self.in_blockquote:
            self.bq_content.append(marker)
        else:
            self.output.append(marker)

    def _flush_table(self):
        if not self.table_rows:
            return

        self.output.append('\n')

        # Determine if first row is header
        first_row = self.table_rows[0]
        has_header = any(tag == 'th' for tag, _ in first_row)

        if has_header:
            header = first_row
            body = self.table_rows[1:]
        else:
            header = first_row
            body = self.table_rows[1:]

        # Render header
        cols = len(header)
        header_cells = [text for _, text in header]
        self.output.append('| ' + ' | '.join(header_cells) + ' |\n')
        self.output.append('| ' + ' | '.join(['---'] * cols) + ' |\n')

        # Render body
        for row in body:
            cells = [text for _, text in row]
            # Pad if necessary
            while len(cells) < cols:
                cells.append('')
            self.output.append('| ' + ' | '.join(cells) + ' |\n')

        self.output.append('\n')
        self.table_rows = []

    def get_markdown(self):
        result = ''.join(self.output)
        # Clean up excessive newlines
        result = re.sub(r'\n{4,}', '\n\n\n', result)
        # Clean up leading/trailing whitespace on lines
        lines = result.split('\n')
        cleaned = []
        for line in lines:
            if line.startswith('```') or (cleaned and cleaned[-1].rstrip().startswith('```') and not line.startswith('```')):
                cleaned.append(line)  # Preserve code block formatting
            else:
                cleaned.append(line.rstrip())
        result = '\n'.join(cleaned)
        return result.strip() + '\n'


def html_to_markdown(html_content):
    """Convert HTML string to Markdown."""
    converter = HTML2Markdown()
    converter.feed(html_content)
    return converter.get_markdown()


# ============================================================
# Content Extraction
# ============================================================

def fetch_page(url, retries=3):
    """Fetch a page with retries."""
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            })
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.read().decode('utf-8', errors='replace')
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as e:
            if attempt < retries - 1:
                time.sleep(1 * (attempt + 1))
            else:
                print(f"  ERROR fetching {url}: {e}", file=sys.stderr)
                return None


def extract_content(html, content_class="html-content"):
    """Extract the main content div from HTML."""
    # For developers-watch site
    pattern = rf'<div class="{content_class}">(.*)'
    match = re.search(pattern, html, re.DOTALL)
    if match:
        content = match.group(1)
        # Find the closing point - the content ends before table-of-contents or similar
        # We need to find the matching closing div
        # Simple approach: find </div> that precedes 'table-of-contents' or end
        toc_idx = content.find('<div class="table-of-contents"')
        if toc_idx > -1:
            content = content[:toc_idx]
        else:
            # Try to find where sidebar starts
            sidebar_idx = content.find('<div class="sidebar"')
            if sidebar_idx > -1:
                content = content[:sidebar_idx]

        # Remove the outer wrapper tags
        # Strip trailing </div> tags that belong to wrapper
        content = re.sub(r'(</div>\s*){1,5}$', '', content.rstrip())

        return f"<html><head></head><body>{content}</body></html>"

    return None


def extract_content_studio(html):
    """Extract content from studio.blueos.com.cn pages (Astro/Starlight)."""
    # Try sl-markdown-content (Starlight class)
    match = re.search(r'<div class="sl-markdown-content">(.*?)</div>\s*(?:</div>\s*)*(?:<footer|<nav class="pagination|$)', html, re.DOTALL)
    if match:
        content = match.group(1)
        return f"<html><head></head><body>{content}</body></html>"

    # Try broader match
    match = re.search(r'<div class="sl-markdown-content">(.*)', html, re.DOTALL)
    if match:
        content = match.group(1)
        # Cut at footer or pagination nav
        for marker in ['<footer', '<nav class="pagination', '<aside', '</main>']:
            idx = content.find(marker)
            if idx > -1:
                content = content[:idx]
                break
        # Remove trailing div closes
        content = re.sub(r'(</div>\s*){1,10}$', '', content.rstrip())
        return f"<html><head></head><body>{content}</body></html>"

    # Try html-content fallback
    match = re.search(r'<div class="html-content">(.*)', html, re.DOTALL)
    if match:
        content = match.group(1)
        toc_idx = content.find('<div class="table-of-contents"')
        if toc_idx > -1:
            content = content[:toc_idx]
        content = re.sub(r'(</div>\s*){1,5}$', '', content.rstrip())
        return f"<html><head></head><body>{content}</body></html>"

    return None


def extract_sidebar_links(html, path_prefix):
    """Extract sidebar navigation links from HTML."""
    pattern = rf'<a[^>]*href="({path_prefix}[^"]+)"[^>]*>([^<]+)</a>'
    matches = re.findall(pattern, html)
    seen = set()
    links = []
    for href, text in matches:
        clean_href = href.split('?')[0].rstrip('/')
        key = clean_href
        if key not in seen:
            seen.add(key)
            links.append((clean_href, text.strip()))
    return links


def extract_sidebar_links_studio(html):
    """Extract sidebar navigation links from studio.blueos.com.cn pages."""
    # Studio site uses Astro/Starlight with different HTML structure
    matches = re.findall(r'<a[^>]*href="(/[^"]+)"[^>]*>(.*?)</a>', html, re.DOTALL)
    seen = set()
    links = []
    valid_prefixes = ['explore', 'projects', 'write', 'helper', 'debug',
                      'test', 'publish', 'practice', 'releases', 'faq', 'privacy']
    for href, text_html in matches:
        text = re.sub(r'<[^>]+>', '', text_html).strip()
        clean_href = href.rstrip('/')
        if (clean_href not in seen and text and
            any(clean_href.lstrip('/').startswith(p) for p in valid_prefixes)):
            seen.add(clean_href)
            links.append((clean_href, text))
    return links


# ============================================================
# Page Configuration
# ============================================================

# Section definitions with sidebar grouping info
SECTIONS = [
    {
        "id": "reference",
        "name": "01-教程(reference)",
        "base_url": WATCH_BASE,
        "path_prefix": "/reference/",
        "entry_url": "/reference/quickstart/introduction",
        "groups": {
            "quickstart": ("01-快速入门", 1),
            "configuration": ("02-框架", 2),
            "app-service": ("03-页面", 3),
            "widget": ("04-卡片", 4),
            "extend": ("05-扩展能力", 5),
            "perf-guide": ("06-性能优化", 6),
            "question-answer": ("07-其他", 7),
        }
    },
    {
        "id": "component",
        "name": "02-UI组件(component)",
        "base_url": WATCH_BASE,
        "path_prefix": "/component/",
        "entry_url": "/component/common/rule",
        "groups": {
            "common": ("01-通用", 1),
            "basic": ("02-基础组件", 2),
            "table": ("03-表单组件", 3),
            "container": ("04-容器组件", 4),
            "extend": ("05-扩展组件", 5),
            "others": ("06-其他组件", 6),
            "global": ("07-全局组件", 7),
        }
    },
    {
        "id": "api",
        "name": "03-JS-API(api)",
        "base_url": WATCH_BASE,
        "path_prefix": "/api/",
        "entry_url": "/api/system/app",
        "groups": {
            "system": ("01-系统", 1),
            "ai": ("02-AI", 2),
            "connect": ("03-互联互通", 3),
            "storage": ("04-数据存储", 4),
            "health": ("05-运动健康", 5),
            "extend": ("06-扩展", 6),
            "common": ("07-通用", 7),
        }
    },
    {
        "id": "native",
        "name": "04-Native-API(native)",
        "base_url": WATCH_BASE,
        "path_prefix": "/native/",
        "entry_url": "/native/quickstart/introduction",
        "groups": {
            "quickstart": ("01-概述", 1),
            "package": ("02-包管理", 2),
            "network": ("03-网络", 3),
            "file": ("04-文件", 4),
            "geolocation": ("05-地理位置", 5),
            "device": ("06-设备", 6),
            "cipher": ("07-密码", 7),
            "stdlibsupport": ("08-标准库", 8),
        }
    },
    {
        "id": "tool",
        "name": "05-工具(tool)",
        "base_url": STUDIO_BASE,
        "path_prefix": "/",
        "entry_url": "/explore/intro",
        "groups": {
            "explore": ("01-探索", 1),
            "projects": ("02-项目管理", 2),
            "write": ("03-编写代码", 3),
            "helper": ("04-辅助工具", 4),
            "debug": ("05-调试", 5),
            "test": ("06-测试", 6),
            "publish": ("07-发布", 7),
            "practice": ("08-最佳实践", 8),
            "releases": ("09-版本说明", 9),
            "faq": ("10-常见问题", 10),
            "privacy": ("11-隐私政策", 11),
        }
    },
]


def get_group_for_path(path, section):
    """Determine which group a path belongs to based on its URL structure."""
    # Remove leading slash and split
    parts = path.strip('/').split('/')

    if section["id"] == "tool":
        # Tool paths are like /explore/intro, /debug/compile
        if len(parts) >= 1:
            return parts[0]
    else:
        # Other sections: /reference/quickstart/introduction -> quickstart
        if len(parts) >= 2:
            return parts[1]

    return "other"


def get_filename_for_path(path, title):
    """Generate a filename from the page title and path to ensure uniqueness."""
    # Clean the title for use as filename
    name = title.strip()
    # Remove characters that are problematic in filenames
    name = re.sub(r'[<>:"/\\|?*]', '', name)
    name = re.sub(r'\s+', ' ', name).strip()
    if not name:
        # Use last part of path
        name = path.strip('/').split('/')[-1]

    # Use path suffix to disambiguate common titles like "概述"
    parts = path.strip('/').split('/')
    path_suffix = parts[-1] if parts else ''
    # Clean path_suffix for filename
    path_suffix = re.sub(r'[<>:"/\\|?*]', '', path_suffix)

    return name, path_suffix + '.md'


def process_page(url, output_path, title, is_studio=False):
    """Fetch a page and save it as markdown."""
    html = fetch_page(url)
    if not html:
        return False, f"Failed to fetch: {url}"

    # Extract content based on site type
    if is_studio:
        content_html = extract_content_studio(html)
        if not content_html:
            content_html = extract_content(html)
    else:
        content_html = extract_content(html)
        if not content_html:
            content_html = extract_content_studio(html)

    if not content_html:
        return False, f"Failed to extract content: {url}"

    # Convert to markdown
    markdown = html_to_markdown(content_html)

    # Ensure directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Write file
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(markdown)

    return True, output_path


def process_section(section):
    """Process an entire section: fetch sidebar, then fetch all pages."""
    print(f"\n{'='*60}")
    print(f"Processing section: {section['name']}")
    print(f"{'='*60}")

    # Fetch the entry page to get sidebar links
    entry_url = section["base_url"] + section["entry_url"]
    html = fetch_page(entry_url)
    if not html:
        print(f"  ERROR: Failed to fetch entry page: {entry_url}")
        return []

    # Extract sidebar links
    if section["id"] == "tool":
        links = extract_sidebar_links_studio(html)
    else:
        links = extract_sidebar_links(html, f'/{section["id"]}/')

    print(f"  Found {len(links)} pages in sidebar")

    section_dir = os.path.join(BASE_DIR, section["name"])
    os.makedirs(section_dir, exist_ok=True)

    results = []
    group_pages = {}  # group_name -> [(title, filename, path)]
    used_filenames = {}  # group_name -> set of filenames (to detect duplicates)

    for href, title in links:
        group_key = get_group_for_path(href, section)
        group_info = section["groups"].get(group_key)
        if group_info:
            group_name = group_info[0]
        else:
            group_name = group_key

        display_title, path_filename = get_filename_for_path(href, title)

        # Detect filename conflicts within the same group
        if group_name not in used_filenames:
            used_filenames[group_name] = {}

        # First try using display_title as filename
        preferred_filename = display_title + '.md'
        if preferred_filename not in used_filenames[group_name]:
            filename = preferred_filename
        else:
            # Use path-based filename for disambiguation
            filename = path_filename
            if filename in used_filenames[group_name]:
                # Last resort: add full path hash
                parts = href.strip('/').split('/')
                filename = '-'.join(parts[-2:]) + '.md'

        used_filenames[group_name][filename] = True

        # Build output path
        if group_name:
            group_dir = os.path.join(section_dir, group_name)
        else:
            group_dir = section_dir

        output_path = os.path.join(group_dir, filename)

        url = section["base_url"] + href
        results.append((url, output_path, title, group_name))

        if group_name not in group_pages:
            group_pages[group_name] = []
        group_pages[group_name].append((title, filename, href))

    # Process pages with thread pool (limited concurrency to be polite)
    is_studio = (section["id"] == "tool")
    processed = 0
    failed = 0
    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = {}
        for url, output_path, title, group_name in results:
            future = executor.submit(process_page, url, output_path, title, is_studio)
            futures[future] = (url, output_path, title)

        for future in as_completed(futures):
            url, output_path, title = futures[future]
            success, msg = future.result()
            if success:
                processed += 1
                print(f"  [{processed}/{len(results)}] OK: {title}")
            else:
                failed += 1
                print(f"  [{processed + failed}/{len(results)}] FAIL: {msg}")

    # Generate section README
    readme_path = os.path.join(section_dir, "README.md")
    with open(readme_path, 'w', encoding='utf-8') as f:
        section_title = section["name"].split('-', 1)[1].split('(')[0]
        f.write(f"# {section_title}\n\n")
        f.write(f"本章节共 {len(links)} 个文档页面。\n\n")
        f.write("## 目录\n\n")

        for group_name in sorted(group_pages.keys(),
                                  key=lambda g: section["groups"].get(
                                      next((k for k, v in section["groups"].items() if v[0] == g), ""),
                                      (g, 99))[1]):
            pages = group_pages[group_name]
            f.write(f"### {group_name}\n\n")
            for title, filename, href in pages:
                rel_path = f"{group_name}/{filename}"
                f.write(f"- [{title}]({rel_path})\n")
            f.write("\n")

    print(f"\n  Section complete: {processed} OK, {failed} failed")
    return results


def generate_main_readme():
    """Generate the main README.md."""
    readme_path = os.path.join(BASE_DIR, "README.md")
    with open(readme_path, 'w', encoding='utf-8') as f:
        f.write("# BlueOS 开发文档\n\n")
        f.write("本文档从 [vivo BlueOS 开发者文档](https://developers.vivo.com/product/blueos/doc/common/reference/quickstart/introduction) 抓取保存。\n\n")
        f.write("## 目录\n\n")

        for section in SECTIONS:
            section_title = section["name"].split('-', 1)[1].split('(')[0]
            f.write(f"### [{section_title}]({section['name']}/README.md)\n\n")

            for group_key in sorted(section["groups"].keys(),
                                     key=lambda k: section["groups"][k][1]):
                group_name = section["groups"][group_key][0]
                f.write(f"- [{group_name}]({section['name']}/{group_name}/)\n")
            f.write("\n")


def main():
    print("BlueOS Documentation Scraper")
    print(f"Output directory: {BASE_DIR}")

    total_processed = 0
    total_failed = 0

    for section in SECTIONS:
        results = process_section(section)
        for url, output_path, title, group in results:
            pass

    generate_main_readme()

    print(f"\n{'='*60}")
    print("All sections complete!")
    print(f"Output directory: {BASE_DIR}")

    # Count generated files
    md_count = 0
    for root, dirs, files in os.walk(BASE_DIR):
        if 'scripts' in root:
            continue
        for f in files:
            if f.endswith('.md'):
                md_count += 1
    print(f"Total markdown files generated: {md_count}")


if __name__ == "__main__":
    main()
