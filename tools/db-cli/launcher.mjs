import { existsSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { fileURLToPath, URL } from "node:url";
import path from "node:path";
import process from "node:process";
import console from "node:console";

const root = fileURLToPath(new URL("../../", import.meta.url));

const python = path.join(
    root,
    ".venv",
    ...(process.platform === "win32" ? ["Scripts", "python.exe"] : ["bin", "python"])
);

if (!existsSync(python)) {
    console.error("ERROR: ReliefRoot Python virtual environment not found.");
    console.error("Create it using: python -m venv .venv");
    console.error("Install dependencies from tools/db-cli/requirements.txt.");
    process.exit(1);
}

const result = spawnSync(python, process.argv.slice(2), {
    cwd: root,
    stdio: "inherit",
});

if (result.error) {
    console.error(`ERROR: ${result.error.message}`);
    process.exit(1);
}

process.exit(result.status ?? 1);
