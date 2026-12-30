// DendryNexus only understands '/' in source paths, so builds fail on Windows.
// Runs after every `npm install` / `npm ci` to normalize '\' to '/'.
const fs = require('fs');
const path = require('path');

const target = path.join(
  __dirname, '..', 'node_modules', 'dendrynexus', 'lib', 'parsers', 'compiler.js');
const original = 'const {name:sourcePath, contents} = file;';
const patched =
  "const contents = file.contents, sourcePath = file.name.replace(/\\\\/g, '/');";

const code = fs.readFileSync(target, 'utf8');
if (code.includes(patched)) {
  console.log('dendrynexus: Windows path fix already applied.');
} else if (code.includes(original)) {
  fs.writeFileSync(target, code.replace(original, () => patched));
  console.log('dendrynexus: Windows path fix applied.');
} else {
  console.warn('dendrynexus: code to patch not found; it may have changed ' +
    'upstream. Windows builds may fail.');
}
