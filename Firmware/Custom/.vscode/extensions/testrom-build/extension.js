// Two buttons in the status bar, for the folder Firmware/Custom:
//   Build   AssembleAll.ps1
//   Flash   asks which ROM the One ROM should boot, then FlashFirmware.ps1, which assembles the testroms first
// The scripts run directly in a terminal, not as a VS Code task: before a task, VS Code first starts every
// extension that has tasks of its own (ESP-IDF, PlatformIO, ...), and that takes seconds.
import { workspace, window, StatusBarAlignment, commands } from 'vscode';
import { existsSync, rmSync, readFileSync } from 'fs';
import { tmpdir } from 'os';
import { dirname, join } from 'path';

const custom = () => workspace.workspaceFolders[0].uri.fsPath;
const firmware = () => dirname(custom());

const quote = text => `'${text.replace(/'/g, "''")}'`;

let terminal;
const ready = join(tmpdir(), `testrom-build-${process.pid}`);   // exists when the script is finished

async function run(name, script, args = '') {
    if (terminal && terminal.exitStatus === undefined && !existsSync(ready)) {   // don't break off programming
        terminal.show(true);
        window.showWarningMessage(`${terminal.name} is still running.`);
        return;
    }
    await workspace.saveAll(false);
    if (terminal) terminal.dispose();
    rmSync(ready, { force: true });
    terminal = window.createTerminal({
        name,
        cwd: dirname(script),
        shellPath: 'powershell.exe',
        // -NoExit: the output stays on the screen
        shellArgs: ['-NoLogo', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-NoExit', '-Command',
            `try { & ${quote(script)} ${args} } finally { [IO.File]::WriteAllText(${quote(ready)}, '') }`]
    });
    terminal.show(true);
}

const build = () => run('Build', join(custom(), 'AssembleAll.ps1'));

async function flash() {
    const config = JSON.parse(readFileSync(join(firmware(), 'PM2528OneromConfig.json'), 'utf8').replace(/^\uFEFF/, ''));
    // The same numbers as the menu of FlashFirmware.ps1: plugins don't count.
    const slots = config.chip_sets.filter(set =>
        ![...(set.chips || []), ...(set.chips || [])].some(chip => chip.type.endsWith('_plugin')));
    const choice = await window.showQuickPick(
        [{ label: 'Use the SEL jumpers', slot: 0 },
         ...slots.map((set, i) => ({ label: set.description, slot: i + 1 }))],
        { title: 'Flash the One ROM', placeHolder: 'Which ROM should the One ROM boot? Esc = cancel' });
    if (choice) await run('Flash', join(firmware(), 'FlashFirmware.ps1'), `-Slot ${choice.slot} -Build`);
}

export function activate(context) {
    const add = (id, text, tooltip, action, priority) => {
        const button = window.createStatusBarItem(`${id}.button`, StatusBarAlignment.Left, priority);
        button.name = text.replace(/\$\(.*?\) /, 'Testrom: ');
        button.text = text;
        button.tooltip = tooltip;
        button.command = id;
        button.show();
        context.subscriptions.push(button, commands.registerCommand(id, action));
    };
    add('testromBuild.assembleAll', '$(tools) Build', 'Assemble all testroms', build, 2);
    add('testromBuild.flash', '$(zap) Flash', 'Assemble all testroms and program the One ROM', flash, 1);
}
