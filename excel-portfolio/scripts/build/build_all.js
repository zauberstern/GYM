#!/usr/bin/env node
const { spawnSync } = require('child_process');
const path = require('path');

const scripts = [
  'build_model_01.js',
  'build_model_02.js',
  'build_model_03.js',
  'build_model_04.js',
  'build_model_05.js',
  'build_model_06.js',
  'build_model_07.js',
  'build_model_08.js',
];

for (const s of scripts) {
  const p = path.join(__dirname, s);
  console.log('\n>>>', s);
  const r = spawnSync(process.execPath, [p], { stdio: 'inherit' });
  if (r.status !== 0) {
    console.error('Failed', s);
    process.exit(r.status || 1);
  }
}
console.log('\nAll builds complete.');
