"""Inventory local commands without launching them. Reports stay local."""
import hashlib
import json
import os
from pathlib import Path
import shutil
from importlib import metadata

ROOT = Path(__file__).resolve().parent
COMMANDS = "if1-tex InfamousModManager - quickbms 7z HxD imhex 010editor kaitai-struct-compiler hexfiend binwalk vbindiff bcompare die objdump ghidraRun ida binaryninja r2 cutter rizin gdb cstool clang ghidra-mcp rpcs3 cheatengine systeminformer procmon procexp vmmap x64dbg qrenderdoc ninjaripper ngfx gfxrecon-replay vulkaninfo apitrace - blender noesis meshlab cloudcompare assimp open3d - godot gltf-transform gltfpack gimp paintdotnet krita texconv nvtt_export compressonatorcli PVRTexToolCLI magick texturepacker - - - - vgmstream-cli audacity ffmpeg foobar2000 mediainfo python code devenv git githubdesktop cmake dotnet rustc".split()
PACKAGES = {23:"capstone", 45:"open3d", 46:"trimesh", 62:"pybullet",
            76:"construct", 77:"numpy", 78:"Pillow", 79:"PySide6", 80:"jupyterlab"}


def inspect_tool(tool):
    index = tool["id"]
    override = os.getenv(f"IF_TOOL_{index}")
    command = tool.get("command") or (COMMANDS[index-1] if index <= len(COMMANDS) else None)
    location = override or (shutil.which(command) if command and command != "-" else None)
    evidence = []
    if location:
        path = Path(location).expanduser()
        if not path.is_file():
            return "missing configured file", evidence
        try:
            with path.open("rb") as stream:
                digest = hashlib.file_digest(stream, "sha256").hexdigest()
        except OSError:
            return "unreadable", evidence
        evidence.append(dict(path=str(path.resolve()), sha256=digest))
        if index == 2 and path.suffix.lower() == ".zip":
            return "archive only", evidence
    if index in PACKAGES:
        try:
            evidence.append(dict(package=PACKAGES[index], version=metadata.version(PACKAGES[index])))
        except metadata.PackageNotFoundError:
            pass
    return ("present" if evidence else "not detected in scope"), evidence


def main():
    tools = json.loads((ROOT / "tools.json").read_text(encoding="utf-8-sig"))
    for tool in tools:
        tool["installation"], tool["evidence"] = inspect_tool(tool)
    (ROOT / "STATUS.json").write_text(json.dumps(tools, indent=2), encoding="utf8")
    print(f"Checked {len(tools)} entries. Local report saved to STATUS.json.")


if __name__ == "__main__":
    main()
