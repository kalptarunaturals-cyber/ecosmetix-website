#!/bin/sh
# Edit the readable sources in tools/src/, then run this to rebuild the minified files the site serves.
E=/opt/npm-tools/node_modules/esbuild/bin/esbuild
[ -x "$E" ] || E="npx --yes esbuild"
$E tools/src/style.css --minify --outfile=assets/css/style.css
$E tools/src/main.js --minify --outfile=assets/js/main.js
