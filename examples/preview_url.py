import re

def preview_url(sandbox_id: str, port: int, domain: str) -> str:
    if not re.fullmatch(r'[a-z0-9]{1,40}', sandbox_id):
        raise ValueError('Unsupported sandbox ID')
    if not isinstance(port, int) or isinstance(port, bool) or not 1 <= port <= 65535:
        raise ValueError('Invalid port')
    if not re.fullmatch(r'[a-z0-9]+(?:[.-][a-z0-9]+)*\.[a-z]{2,63}', domain):
        raise ValueError('Invalid base domain')
    return f'https://preview-{port}-{sandbox_id}.{domain}'
