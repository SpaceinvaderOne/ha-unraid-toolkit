"""Inspect selected Home Assistant entities from an interactive terminal. Python 3.10+."""
import argparse
import getpass
import http.client
import ipaddress
import json
import re
import ssl
import sys
import warnings
from urllib.parse import urlsplit


def endpoint(text):
    address = urlsplit(text.strip())
    if (address.scheme not in ('http', 'https') or not address.hostname
            or address.username is not None or address.password is not None
            or address.path not in ('', '/') or address.query or address.fragment
            or not re.fullmatch(r'[a-zA-Z0-9.:-]+', address.hostname)
            or address.port == 0):
        raise ValueError('Enter just the Home Assistant address, including http:// or https:// and the port.')
    if address.scheme == 'http':
        try:
            ip = ipaddress.ip_address(address.hostname)
        except ValueError:
            ip = None
        if not ip or not any(ip in ipaddress.ip_network(net) for net in
                             ('10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16', '127.0.0.0/8', '::1/128', 'fc00::/7')):
            raise ValueError('For HTTP, use a private numeric LAN address. Prefer HTTPS.')
    return address


def request(address, path, token):
    cls = http.client.HTTPSConnection if address.scheme == 'https' else http.client.HTTPConnection
    connection = cls(address.hostname, address.port, timeout=12)
    try:
        connection.request('GET', path, headers={'Authorization': 'Bearer ' + token, 'Accept': 'application/json'})
        response = connection.getresponse()
        if response.status != 200:
            return response.status, None
        data = response.read(24 * 1024 * 1024 + 1)
        if len(data) > 24 * 1024 * 1024:
            raise ValueError('Response too large. Use the manual method.')
        return 200, json.loads(data)
    finally:
        connection.close()


def rows(states, keyword):
    if not isinstance(states, list):
        raise ValueError('Expected a list from Home Assistant.')
    matches = []
    for entry in states:
        if not isinstance(entry, dict):
            continue
        entity = entry.get('entity_id', '')
        if not re.fullmatch(r'(?:sensor|binary_sensor|switch|light|fan|button|input_boolean|update|media_player)\.[a-z0-9_]+', entity):
            continue
        if keyword.lower() in entity.lower():
            matches.append(entity)
    return sorted(set(matches))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['check', 'list', 'verify'])
    args = parser.parse_args()
    if not sys.stdin.isatty() or not sys.stdout.isatty():
        raise ValueError('Run this yourself in an interactive terminal, without redirects.')
    address = endpoint(input('Home Assistant address including protocol and port: '))
    print('Destination:', address.geturl())
    if address.scheme == 'http':
        print('HTTP sends the token unencrypted. Use only a trusted private network.')
    if input('Check the address against your browser. Type yes to continue: ').strip() != 'yes':
        return 1
    keyword = ''
    if args.mode == 'list':
        keyword = input('Part of an entity ID, e.g. media_server: ').strip()
        if not re.fullmatch(r'[a-zA-Z0-9_]{3,80}', keyword):
            raise ValueError('Use at least three letters, digits or underscores.')
    warnings.simplefilter('error', getpass.GetPassWarning)
    token = getpass.getpass('Home Assistant token (hidden): ').strip()
    if not token or not token.isascii() or not token.isprintable() or ' ' in token:
        raise ValueError('Check the token and try again.')
    code, data = request(address, '/api/', token)
    if args.mode == 'verify':
        if code == 401:
            print('HTTP 401. This endpoint rejected the token. This checks this token only.')
            return 0
        if code == 200:
            print('The endpoint still accepts the request. Check the token in your profile.')
        else:
            print('Verification inconclusive. HTTP', code)
        return 1
    if code != 200 or not isinstance(data, dict) or data.get('message') != 'API running.':
        print('Home Assistant API check failed. HTTP', code)
        return 1
    print('Home Assistant API connected.')
    if args.mode == 'list':
        code, data = request(address, '/api/states', token)
        if code != 200:
            print('Could not read entities. HTTP', code)
            return 1
        result = rows(data, keyword)
        print('Matching entity IDs:', len(result))
        for entity in result[:100]:
            print(entity)
        if len(result) > 100:
            print('Showing the first 100. Try a more specific search.')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (getpass.GetPassWarning, EOFError, KeyboardInterrupt):
        sys.exit('Stopped without further requests.')
    except (ssl.SSLError, OSError, http.client.HTTPException):
        sys.exit('Connection failed. Check the address, network and certificate. No access check confirmed.')
    except (ValueError, TypeError, KeyError):
        sys.exit('Check the address, search text and token. Use a private numeric address for HTTP. No result confirmed.')
