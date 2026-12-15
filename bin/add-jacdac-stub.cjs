#!/usr/bin/env node
/**
 * (c) 2026, Micro:bit Educational Foundation and contributors
 *
 * SPDX-License-Identifier: MIT
 */

// Adds the jacdac module's stub to the copied typeshed files.
const fs = require("fs");
const dir = "src/micropython/main";
const pyi = fs.readFileSync("src/micropython/jacdac.pyi", "utf8");
for (const f of fs.readdirSync(dir).filter((f) => /^typeshed\..+\.json$/.test(f))) {
  const t = JSON.parse(fs.readFileSync(`${dir}/${f}`, "utf8"));
  t.files["/typeshed/stdlib/jacdac.pyi"] = pyi;
  t.files["/typeshed/stdlib/VERSIONS"] += "\njacdac: 3.0-";
  fs.writeFileSync(`${dir}/${f}`, JSON.stringify(t));
}
