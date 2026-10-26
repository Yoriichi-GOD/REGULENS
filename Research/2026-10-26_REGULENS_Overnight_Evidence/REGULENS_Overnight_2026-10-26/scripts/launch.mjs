import {spawn} from 'node:child_process';
import {existsSync} from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const local=path.join(root,'.venv',process.platform==='win32'?'Scripts/python.exe':'bin/python');
const child=spawn(existsSync(local)?local:'python',['scripts/start_dev.py',...process.argv.slice(2)],{cwd:root,stdio:'inherit'});
child.on('exit',code=>process.exitCode=code||0);
