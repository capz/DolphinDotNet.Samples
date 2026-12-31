#!/usr/bin/env python3
"""Verify that every sample can resolve from NuGet, independently of framework source."""
import json
import pathlib
import re
import struct
import xml.etree.ElementTree as ET
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[1]
VERSION = "0.1.0-preview.441.1"
sdk = json.loads((ROOT / "global.json").read_text())["msbuild-sdks"]["DolphinDotNet.Sdk"]
props = ET.parse(ROOT / "Directory.Build.props").getroot()
version = props.find(".//DndPackageVersion").text
assert sdk == version == VERSION, (sdk, version)
projects = list(ROOT.glob("*/*.csproj"))
assert len(projects) == 18, f"Expected 18 projects, got {len(projects)}"
for path in projects:
    xml = ET.parse(path).getroot()
    assert xml.attrib.get("Sdk") == "DolphinDotNet.Sdk", str(path)
    refs = xml.findall(".//PackageReference")
    assert len(refs) == 1 and refs[0].attrib == {
        "Include": "DolphinDotNet.GameCube", "Version": "$(DndPackageVersion)"
    }, str(path)
    assert not xml.findall(".//ProjectReference"), str(path)
    sln = path.with_suffix(".sln")
    assert sln.is_file(), str(path)
    source = sln.read_text()
    assert "DolphinDotNet.GameCube.csproj" not in source
    assert "DolphinDotNet.Core.csproj" not in source
    assert not re.search(r"\.\.\\\.\.\\src\\", source), str(sln)
# Check the actual embedded data, including the stride of each v3 mesh.
for source, mesh_count in (("Fox/ShipModel.g.cs", 1), ("ShaderDemo/ImportedPanels.g.cs", 2)):
    values = (ROOT / source).read_text().split("new byte[]{", 1)[1].split("}", 1)[0]
    package = bytes(int(value) for value in values.split(",") if value.strip())
    assert struct.unpack_from(">4sIII", package) == (b"DNDM", 3, len(package), 6), source
    kind, start, size = struct.unpack_from(">III", package, 32)
    assert kind == 2 and start % 32 == 0 and start + size <= len(package), source
    assert struct.unpack_from(">I", package, start)[0] == mesh_count, source
    offset = start + 4
    for _ in range(mesh_count):
        vertices, indices = struct.unpack_from(">II", package, offset + 12)
        stride = struct.unpack_from(">I", package, offset + 44)[0]
        assert stride == 24 and 0 < vertices <= 65536 and indices > 0, source
        offset = ((offset + 48 + 31) & ~31) + vertices * stride + indices * 2
    assert offset == start + size, source

controller = ROOT / "ControllerInput"
for filename in ("Program.cs", "ControllerSession.cs", "README.md"):
    assert (controller / filename).is_file(), f"Missing controller sample file: {filename}"
controller_project = ET.parse(controller / "ControllerInput.csproj").getroot()
assert controller_project.findtext(".//DndSampleControls") == "false", \
    "ControllerInput must reserve Z and Start for input visualization"
for filename in ("controller_input_capture.py", "controller_input.Dockerfile"):
    assert (ROOT / "ci" / filename).is_file(), f"Missing controller native acceptance tool: {filename}"
# The required native matrix must explicitly cover all migrated applications.
workflow = (ROOT / ".github/workflows/samples.yml").read_text()
groups = dict(re.findall(r'^\s*(\w+)\) samples="([^"]+)" ;;', workflow, re.M))
assert set(groups) == {"basics", "games", "services", "ipl", "controller"}, groups
matrix = re.search(r"group:\s*\[([^\]]+)\]", workflow)
assert matrix and {name.strip() for name in matrix[1].split(',')} == set(groups)
native_samples = Counter(name for samples in groups.values() for name in samples.split())
assert native_samples == Counter(path.stem for path in projects), \
    "Every sample must appear exactly once in the packaged native build groups"
for condition in ("DND_AOT_COMPILER", " --aot ", "DndBuildNative=true",
                  "DndBuildBackend=Docker", "verify_aot.py"):
    assert condition in workflow, condition
print(f"All {len(projects)} sample projects use NuGet preview {VERSION} and require native AOT CI.")
