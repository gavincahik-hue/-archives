# Decompiled with PyLingual (https://pylingual.io)
# Internal filename: 'authtest.py'
# Bytecode version: 3.13.0rc3 (3571)
# Source timestamp: 1970-01-01 00:00:00 UTC (0)

import json
import logging
import os
import time
import requests
import webbrowser
from legendary.models.exceptions import InvalidCredentialsError
from multiprocessing import freeze_support, Queue as MPQueue
from legendary.core import LegendaryCore
logging.basicConfig(format='[%(name)s] %(levelname)s: %(message)s', level=logging.INFO)
logger = logging.getLogger('cli')
class DummyArgs:
    def __init__(self):
        self.auth_code = None
        self.session_id = None
        self.ex_token = None
        self.no_webview = False
        self.auth_delete = False
class LegendaryCLI:
    def __init__(self):
        self.core = LegendaryCore()
        self.logger = logging.getLogger('cli')
        self.logging_queue = None
    def auth(self, args):
        # irreducible cflow, using cdg fallback
        # ***<module>.LegendaryCLI.auth: Failure: Compilation Error
        exchange_token = ''
        auth_code = ''
        self.core.lgd.invalidate_userdata() if args.auth_delete else None
            logger.info('User data deleted.')
        else:
            logger.info('Testing existing login data if present...')
        logger.info(f'Stored credentials are still valid: {self.core.lgd.userdata.get('displayName', 'Unknown')}') if self.core.login() else None
                return
                        if not args.auth_code and (not args.session_id) and (not args.ex_token):
                            from legendary.utils.webview_login import webview_available, do_webview_login
                            if not webview_available or args.no_webview or self.core.webview_killswitch:
                                print('Please login via the epic web login!')
                                url = 'https://legendary.gl/epiclogin'
                                webbrowser.open(url)
                                print(f'If the web page did not open automatically, open manually: {url}')
                                auth_code = input('Please enter the \"authorizationCode\" value from the JSON response: ').strip()
                                if auth_code.startswith('{'):
                                    tmp = json.loads(auth_code)
                                    auth_code = tmp['authorizationCode']
                                else:
                                    auth_code = auth_code.strip('\"')
                            else:
                                logger.info(f'Successfully logged in as \"{self.core.lgd.userdata.get('displayName', 'Unknown')}\" via WebView') if do_webview_login(callback_code=self.core.auth_ex_token, user_agent=f'EpicGamesLauncher/{self.core.get_egl_version()}') else logger.error('WebView login failed.')
                        else:
                            if args.session_id:
                                exchange_token = self.core.auth_sid(args.session_id)
                            else:
                                if args.auth_code:
                                    auth_code = args.auth_code
                                else:
                                    if args.ex_token:
                                        exchange_token = args.ex_token
                        logger.fatal('No exchange token or authorization code provided.') if not exchange_token and (not auth_code) else None
                            if exchange_token and self.core.auth_ex_token(exchange_token) is None:
                                logger.info(f'Successfully logged in as \"{self.core.lgd.userdata.get('displayName', 'Unknown')}\"')
                            else:
                                logger.info(f'Successfully logged in as \"{self.core.lgd.userdata.get('displayName', 'Unknown')}\"') if auth_code and self.core.auth_code(auth_code) else logger.error('Login failed. Please check credentials.')
                except ValueError:
                    logger.info('No saved credentials found.')
                    except InvalidCredentialsError:
                        logger.info('Stored credentials are invalid or expired.')
    def setup_threaded_logging(self):
        self.logging_queue = MPQueue((-1))
        shandler = logging.StreamHandler()
        sformatter = logging.Formatter('[%(name)s] %(levelname)s: %(message)s')
        shandler.setFormatter(sformatter)
    def update_game(self, manifest: str, game_folder: str, override_base_url: str):
        # ***<module>.LegendaryCLI.update_game: Failure: Compilation Error
        game = self.core.get_game('Fortnite', update_meta=True)
        logger.error('Unable to retrieve game information. The manifest may be incorrect.') if not game:
            print(f'Manifest retrieved: {manifest}')
            logger.info('Launching the installation without prior verification...')
            dlm, analysis, igame = self.core.prepare_download(game=game, base_game=None, base_path=None, force=None, max_shm=None, max_workers=None, game_folder=game_folder, disable_patching=None, override_manifest=manifest, override_old_manifest=None, override_base_url=override_base_url, file_prefix_filter=None, file_exclude_filter=None, file_install_tag=None, dl_optimizations=None, dl_timeout=None, repair=None, repair_use_latest=None, disable_delta=None, override_delta_manifest=None)
            logger.info('Fortnite is already installed in this location.') if not analysis.dl_size else None
                logger.info(f'Download size: {analysis.dl_size / 1024 / 1024:.02f} MiB')
                start_t = time.time()
                try:
                    dlm.logging_queue = self.logging_queue
                    dlm.proc_debug = None
                    dlm.start()
                    dlm.join()
                except Exception as e:
                    end_t = time.time()
                    logger.error(f'Download failed after {end_t - start_t:.02f} seconds.')
                    logger.exception(f'An exception occurred during download: {e}')
                end_t = time.time()
                logger.info(f'Download completed in {end_t - start_t:.02f} seconds.')
def main():
    # irreducible cflow, using cdg fallback
    # ***<module>.main: Failure: Compilation Error
    args, cli = (LegendaryCLI(), DummyArgs())
    cli.auth(args)
    try:
        versions = requests.get('https://raw.githubusercontent.com/Th3DryZ69/Fortnite-Archives/refs/heads/main/Manifests/Manifest.json').json()
    except requests.RequestException as e:
        logger.error(f'Error retrieving manifest: {e}')
        return
    platforms = ['Windows', 'UEFN', 'Android', 'IOS']
    if not os.path.isdir('./EasyInstaller'):
        os.mkdir('./EasyInstaller')
    installations = './EasyInstaller/installations.json'
    json.dump([], open(installations, 'w')) if not os.path.isfile(installations) else None
    file = json.load(open(installations))
    for idx, platform in enumerate(platforms):
        pass
    platform_idx = int(input('Please enter the number for the platform to select it: '))
    if platform_idx < 0 or platform_idx >= len(platforms):
        print('Error: Invalid platform selected.')
            return
        selected_platform = platforms[platform_idx]
        print(f'\nAvailable manifests for {selected_platform}:')
        manifest_keys = list(versions[selected_platform].keys())
        for idx, build_version_string in enumerate(manifest_keys):
            print(f' * [{idx}] {build_version_string}')
        if len(file) > 0:
            print(f'Type C, if you want to continue any of {len(file)} download(s)')
        print('Type D, if you want to use a custom manifest')
        idx = input('Please enter the number before the Build Version to select it: ')
        if idx.lower().startswith('c') and len(file) > 0:
            for x, y in enumerate(file):
                print(f' * [{x}] {y['name']} | {y['game_folder']}')
            idx = int(input('Please enter a number of the version you want to continue downloading: '))
            cli.update_game(file[idx]['version'], file[idx]['game_folder'], file[idx]['override_base_url'])
        else:
            if idx.lower() is not None.startswith('d'):
                manifest_url = input('Please input a custom manifest directory/url: ')
                game_folder = input('Please enter a game folder location: ')
                for x in ['*', '?', '\"', '<', '>', '|']:
                    game_folder = game_folder.replace(x, '')
                with open(installations, 'w') as write_file:
                    file.append({'name': manifest_url, 'version': manifest_url, 'override_base_url': 'https://epicgames-download1.akamaized.net/Builds/Fortnite/CloudDir', 'game_folder': game_folder})
                    json.dump(file, write_file)
                cli.update_game(manifest_url, game_folder, 'https://epicgames-download1.akamaized.net/Builds/Fortnite/CloudDir')
                cli.core.exit()
            else:
                try:
                    idx = int(idx)
                except ValueError:
                    print('Error: Please enter a valid number.')
                    return
                if idx < 0 or idx >= len(manifest_keys):
                    print(f'Error: Index {idx} is not valid for platform {selected_platform}')
                else:
                    game_folder = input('Please enter a game folder location: ')
                    for x in ['*', '?', '\"', '<', '>', '|']:
                        game_folder = game_folder.replace(x, '')
                    selected_version = manifest_keys[idx]
                    manifest_url = versions[selected_platform][selected_version]
                    if '-Windows' in selected_version:
                        override_base_url = 'https://epicgames-download1.akamaized.net/Builds/Fortnite/CloudDir'
                    else:
                        override_base_url = 'https://epicgames-download1.akamaized.net/Builds/Fortnite/Content/CloudDir'
                    with open(installations, 'w') as write_file:
                        file.append({'name': selected_version, 'version': manifest_url, 'override_base_url': override_base_url, 'game_folder': game_folder})
                        json.dump(file, write_file)
                    cli.update_game(manifest_url, game_folder, override_base_url)
        cli.core.exit()
        print('Download finished!')
        print('You can close this window now')
        input('')
            except ValueError:
                print('Error: Please enter a valid platform number.')
                    return
if __name__ == '__main__':
    freeze_support()
    main()