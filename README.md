# inFAMOUS Modding Toolkit

## Local setup

Clone this repository and open PowerShell in its root. Use Python 3.11 or later. The inventory uses only the standard library. It checks the current PATH and Python environment without running the tools.

1. Run `python inventory.py` to check all 80 catalogue entries.
2. For a portable tool outside PATH, set `IF_TOOL_<id>` to its full file path for this terminal session. Find the numeric ID in tools.json. For example, if your portable files are under a local folder in this checkout:

~~~powershell
$env:IF_TOOL_5 = (Resolve-Path ./local/7z.exe).Path
$env:IF_TOOL_2 = (Resolve-Path ./local/InFamousModManager-win-x64.zip).Path
python inventory.py
~~~

3. Read STATUS.json locally. Missing tools are optional unless your workflow needs them. An archive alone does not establish an installation. Detection and SHA-256 fingerprints do not certify compatibility or publisher identity. The report includes your file paths and is excluded from Git.

## Optional installation

PowerShell: `./verify.ps1` performs a read-only PATH check. `./install.ps1` lists candidate packages by default. `./install.ps1 -Id 7 -Install` shows the package and asks for explicit confirmation before installing via winget. Review publisher and source first. No automatic elevation, bulk installation, or direct executable downloads. Windows PowerShell execution policy is left unchanged.

Optional Python dependencies should be installed in a dedicated virtual environment after approval. Scripts were not executed on Windows during package creation.
