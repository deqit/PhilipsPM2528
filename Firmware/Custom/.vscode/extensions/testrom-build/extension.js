// Two buttons in the status bar, for the folder Firmware/Custom:
//   Build   AssembleAll.ps1
//   Flash   asks which ROM the One ROM should boot, then FlashFirmware.ps1, which assembles the testroms first
// The scripts run directly in a terminal, not as a VS Code task: before a task, VS Code first starts every
// extension that has tasks of its own (ESP-IDF, PlatformIO, ...), and that takes seconds.
const vscode = require('vscode');
const fs = require('fs');
const os = require('os');
const path = require('path');

const custom = () => vscode.workspace.workspaceFolders[0].uri.fsPath;
const firmware = () => path.dirname(custom());

const quote = text => `'${text.replace(/'/g, "''")}'`;

let terminal;
const ready = path.join(os.tmpdir(), `testrom-build-${process.pid}`);   // exists when the script is finished

async function run(name, script, args = '') {
    if (terminal && terminal.exitStatus === undefined && !fs.existsSync(ready)) {   // don't break off programming
        terminal.show(true);
        vscode.window.showWarningMessage(`${terminal.name} is still running.`);
        return;
    }
    await vscode.workspace.saveAll(false);
    if (terminal) terminal.dispose();
    fs.rmSync(ready, { force: true });
    terminal = vscode.window.createTerminal({
        name,
        cwd: path.dirname(script),
        shellPath: 'powershell.exe',
        // -NoExit: the output stays on the screen
        shellArgs: ['-NoLogo', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-NoExit', '-Command',
            `try { & ${quote(script)} ${args} } finally { [IO.File]::WriteAllText(${quote(ready)}, '') }`]
    });
    terminal.show(true);
}

const build = () => run('Build', path.join(custom(), 'AssembleAll.ps1'));

async function flash() {
    const config = JSON.parse(fs.readFileSync(path.join(firmware(), 'OneromSet.json'), 'utf8').replace(/^\uFEFF/, ''));
    // The same numbers as the menu of FlashFirmware.ps1: plugins don't count.
    const slots = config.rom_sets.filter(set =>
        ![...(set.chips || []), ...(set.roms || [])].some(chip => chip.type.endsWith('_plugin')));
    const choice = await vscode.window.showQuickPick(
        [{ label: 'Use the SEL jumpers', slot: 0 },
         ...slots.map((set, i) => ({ label: set.description, slot: i + 1 }))],
        { title: 'Flash the One ROM', placeHolder: 'Which ROM should the One ROM boot? Esc = cancel' });
    if (choice) await run('Flash', path.join(firmware(), 'FlashFirmware.ps1'), `-Slot ${choice.slot} -Build`);
}

exports.activate = context => {
    const add = (id, text, tooltip, action, priority) => {
        const button = vscode.window.createStatusBarItem(`${id}.button`, vscode.StatusBarAlignment.Left, priority);
        button.name = text.replace(/\$\(.*?\) /, 'Testrom: ');
        button.text = text;
        button.tooltip = tooltip;
        button.command = id;
        button.show();
        context.subscriptions.push(button, vscode.commands.registerCommand(id, action));
    };
    add('testromBuild.assembleAll', '$(tools) Build', 'Assemble all testroms', build, 2);
    add('testromBuild.flash', '$(zap) Flash', 'Assemble all testroms and program the One ROM', flash, 1);
};
